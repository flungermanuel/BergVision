import re
from pathlib import Path

K8S = Path(__file__).parents[1] / "k8s"
MANIFEST = K8S / "collector-cronjob.yaml"


def setting(text: str, name: str) -> str:
    """Return the value of a "name: value" line; fail if missing or not unique."""
    # Whole value up to an end-of-line comment: the schedule contains spaces
    values = re.findall(rf"^\s*{name}: *(.+?) *(?:#.*)?$", text, flags=re.MULTILINE)
    assert len(values) == 1, f"{name}: expected once, found {values}"
    return values[0]


def test_collector_runs_as_cronjob_every_ten_minutes():
    # F-01, S-2: one run every 10 minutes is 6 requests per hour
    text = MANIFEST.read_text(encoding="utf-8")

    assert "kind: CronJob" in text
    assert setting(text, "namespace") == "plattform"
    assert setting(text, "schedule") == '"*/10 * * * *"'
    # The single pod from slice 1b is replaced, not kept next to the CronJob
    assert not (K8S / "collector-pod.yaml").exists()


def test_failed_run_is_never_repeated_by_kubernetes():
    # R-03: no immediate retry after an error (e.g. 429). Without this the Job
    # would start up to 6 more pods within about 11 minutes.
    text = MANIFEST.read_text(encoding="utf-8")

    assert setting(text, "backoffLimit") == "0"
    assert setting(text, "restartPolicy") == "Never"


def test_runs_never_overlap_and_missed_runs_are_not_caught_up():
    # A hanging run is stopped after 5 minutes, long before the next one;
    # Forbid is the safety net. Missed starts (laptop asleep) are skipped,
    # the 60-minute window of the next run fetches the values anyway.
    text = MANIFEST.read_text(encoding="utf-8")

    assert setting(text, "activeDeadlineSeconds") == "300"
    assert setting(text, "concurrencyPolicy") == "Forbid"
    assert setting(text, "startingDeadlineSeconds") == "300"


def test_last_three_runs_of_each_kind_stay_visible():
    # Q-02 exercise: all 3 failed runs of a 30-minute outage keep their logs
    text = MANIFEST.read_text(encoding="utf-8")

    assert setting(text, "successfulJobsHistoryLimit") == "3"
    assert setting(text, "failedJobsHistoryLimit") == "3"

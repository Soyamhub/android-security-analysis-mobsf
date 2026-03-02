import requests

MOBSF_URL = "http://127.0.0.1:8000"
API_KEY = "90816e16917efc523a0569779bc772cb84d9ca50195e308c918c366788062bc6"

HEADERS = {
    "Authorization": API_KEY
}

def run_mobsf_scan(apk_path):
    with open(apk_path, "rb") as f:
        upload = requests.post(
            f"{MOBSF_URL}/api/v1/upload",
            files={"file": f},
            headers=HEADERS
        ).json()

    scan_hash = upload["hash"]

    requests.post(
        f"{MOBSF_URL}/api/v1/scan",
        data={"hash": scan_hash},
        headers=HEADERS
    )

    report = requests.post(
        f"{MOBSF_URL}/api/v1/report_json",
        data={"hash": scan_hash},
        headers=HEADERS
    ).json()

    return report
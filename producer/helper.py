from copy import deepcopy
import random
from uuid import uuid4
from datetime import datetime, timedelta


document_base = {
    "WebId": "",
    "Id": "",
    "Path": "",
    "RefElementWebIds": "",
    "Security": {
        "CanAnnotate": False,
        "CanDelete": False,
        "CanExecute": False,
        "CanRead": True,
        "CanReadData": True,
        "CanSubscribe": False,
        "CanSubscribeOthers": False,
        "CanWrite": False,
        "CanWriteData": False,
        "HasAdmin": False,
        "Rights": [
            "Read",
            "ReadData"
        ]
    },
    "Links": {
        "Self": "",
        "Attributes": "",
        "EventFrames": "",
        "Database": "",
        "ReferencedElements": "",
        "PrimaryReferencedElement": "",
        "Template": "",
        "Categories": "",
        "InterpolatedData": "",
        "RecordedData": "",
        "PlotData": "",
        "SummaryData": "",
        "Value": "",
        "EndValue": "",
        "Security": "",
        "SecurityEntries": ""
    },
}

document_template_1 = {
    "Name": "LB07 - LINHA 07 BISCOITOS_ZONA 01_09 - QUEIMADOR 09_INDISPONÍVEL",
    "Description": "",
    "TemplateName": "QUEIMADORES DOS FORNOS - INDISPONIBILIDADE - JGU",
    "HasChildren": False,
    "CategoryNames": [],
    "ExtendedProperties": {},
    "StartTime": "2026-01-30T19:55:00Z",
    "EndTime": "9999-12-31T23:59:59Z",
    "Severity": "None",
    "AcknowledgedBy": "",
    "AcknowledgedDate": "1970-01-01T00:00:00Z",
    "CanBeAcknowledged": True,
    "IsAcknowledged": False,
    "IsAnnotated": False,
    "IsLocked": False,
    "AreValuesCaptured": False,
}


def generate_sensor_data() -> dict[str, str]:
    document = deepcopy(document_base)
    document.update(deepcopy(document_template_1))

    web_id = str(uuid4())
    document_id = str(uuid4())

    # Synthetic equipment information
    line = random.randint(1, 20)
    zone = random.randint(1, 10)
    burner = random.randint(1, 20)

    start_time = datetime(2026, 1, 1) + timedelta(
        minutes=random.randint(0, 60 * 24 * 180)
    )

    end_time = start_time + timedelta(
        minutes=random.randint(5, 60 * 24)
    )

    # Base fields
    document["WebId"] = web_id
    document["Id"] = document_id
    document["Path"] = (
        f"\\\\SYNTHETIC\\LINHA {line:02d}\\"
        f"ZONA {zone:02d}\\QUEIMADOR {burner:02d}"
    )
    document["RefElementWebIds"] = str(uuid4())

    # Name
    document["Name"] = (
        f"LB{line:02d} - LINHA {line:02d} "
        f"BISCOITOS_ZONA {zone:02d} - "
        f"QUEIMADOR {burner:02d}_INDISPONÍVEL"
    )

    # Dates
    document["StartTime"] = start_time.strftime(
        "%Y-%m-%dT%H:%M:%SZ"
    )
    document["EndTime"] = end_time.strftime(
        "%Y-%m-%dT%H:%M:%SZ"
    )

    # Links based on WebId
    document["Links"]["Self"] = (
        f"https://synthetic.example/eventframes/{web_id}"
    )

    document["Links"]["Attributes"] = (
        f"https://synthetic.example/eventframes/{web_id}/attributes"
    )

    document["Links"]["EventFrames"] = (
        f"https://synthetic.example/eventframes/{web_id}/eventframes"
    )

    document["Links"]["ReferencedElements"] = (
        f"https://synthetic.example/eventframes/{web_id}/referencedelements"
    )

    document["Links"]["PrimaryReferencedElement"] = (
        f"https://synthetic.example/eventframes/{web_id}/element"
    )

    return document



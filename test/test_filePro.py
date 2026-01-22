import json
import sys
import os
import csv
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from filePro import file_proc

def test_randowmData(tmp_path):
    data = {
        "employees": [
            {"name" : "Aryan", "salary": 50000},
            {"name" : "Yudi", "salary": 60000},
            {"name" : "Ankit", "salary": 70000}
        ]
    }

    json_file = tmp_path / "data.json"
    csv_file = tmp_path / "output.csv"

    with open(json_file, 'w') as jf:
        json.dump(data, jf)

    result = file_proc(str(json_file), str(csv_file))

    assert result == True
    assert os.path.exists(csv_file)

    with open(csv_file, 'r') as cf:
        reader = list(csv.reader(cf))

    assert reader[0] == ["Name", "Salary", "Bonus"]

 
    assert reader[1] == ["Aryan", "50000", "5000.0"]
    assert reader[2] == ["Yudi", "60000", "6000.0"]


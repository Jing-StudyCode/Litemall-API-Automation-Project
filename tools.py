import json


def assert_common(response,status_code=200,code=200,msg='成功'):
    assert response.status_code == status_code
    assert response.json().get("code") == code
    assert msg in response.text

def read_json(file_path):
    test_data = []
    with open(file_path,"r",encoding="utf-8") as f:
        jsonData = json.load(f)
        for case_data in jsonData:
            test_data.append(tuple(case_data.values()))
    return test_data

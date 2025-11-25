# download the build log and code diff for artifacts
from bugswarm.common.rest_api.database_api import DatabaseAPI
import random
import json

bugswarmapi = DatabaseAPI(token = 'ECS245-TOKEN')

## randomly choose artifacts tags
api_filter = '{"lang":{"$in":["Java"]},"status":"active","build_system":{"$in":["Maven","Ant","Gradle"]},"classification.code":{"$in":["Yes","Partial","No","NA"]},"classification.build":{"$in":["Yes","Partial","No","NA"]},"classification.test":{"$in":["Yes","Partial","No","NA"]}}'
artifacts_java = bugswarmapi.filter_artifacts(api_filter)
random_40 = random.sample(artifacts_java, 40)

for a in random_5:
    print(a['current_image_tag'])

for i in image_tags:
    image_tag = i['current_image_tag']
    # code diff
    code_diff = bugswarmapi.get_diff(image_tag)

    # build log
    artifact = bugswarmapi.find_artifact(image_tag).json()
    id = artifact['failed_job']['job_id']
    build_log = bugswarmapi.get_build_log(str(id))

    # write txt
    filename = f"{image_tag}.txt"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("===== CODE DIFF =====\n\n")
        f.write(json.dumps(code_diff['patches'][0], indent=4, ensure_ascii=False))
        f.write("\n\n===== BUILD LOG =====\n\n")
        f.write(build_log)
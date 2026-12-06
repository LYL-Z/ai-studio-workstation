import json, sys
from scenedetect import ContentDetector, SceneManager, open_video
video = open_video(sys.argv[1])
manager = SceneManager()
manager.add_detector(ContentDetector(threshold=27.0))
manager.detect_scenes(video)
scenes = manager.get_scene_list()
print(json.dumps({'scene_count': len(scenes)}))
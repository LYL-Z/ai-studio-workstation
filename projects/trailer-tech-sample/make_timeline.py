import sys
import opentimelineio as otio
timeline = otio.schema.Timeline(name='AI-STUDIO SIGNAL')
video = otio.schema.Track(name='picture', kind=otio.schema.TrackKind.Video)
audio = otio.schema.Track(name='procedural-mix', kind=otio.schema.TrackKind.Audio)
seconds = float(sys.argv[2])
media = otio.schema.ExternalReference(target_url=sys.argv[1])
span = otio.opentime.TimeRange(
    start_time=otio.opentime.RationalTime(0, 24),
    duration=otio.opentime.from_seconds(seconds, 24),
)
video.append(otio.schema.Clip(name='signal-picture', media_reference=media, source_range=span))
audio.append(otio.schema.Clip(name='signal-mix', media_reference=media, source_range=span))
timeline.tracks.append(video)
timeline.tracks.append(audio)
destination = sys.argv[3]
otio.adapters.write_to_file(timeline, destination)
print(destination)
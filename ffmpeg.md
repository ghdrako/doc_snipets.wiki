### FFmpeg
#### Conversion
```
ffmpeg -i some-video.mov same-video.mp4
ffmpeg -i song-video.mp4 song-audio.mp3
```

#### Extract subtitle
```
ffmpeg -i Movie.mkv -map 0:s:0 subs.srt
```
 *    [-i](https://ffmpeg.org/ffmpeg.html#Main-options): Input file URL/path.
 *    [-map](https://ffmpeg.org/ffmpeg.html#Advanced-options): Designate one or more input streams as a source for the output file.
 *    [s:0](https://ffmpeg.org/ffmpeg.html#Stream-specifiers): Select the subtitle stream.

use 0:s:1 to download the second one, 0:s:2 to download the third one, and so on.


To extract more subtitles at once you have to duplicate the -map parameters for each file. Also include -c copy so that it just extracts the file without trying to process it: 
```
ffmpeg -i Movie.mkv -c copy -map 0:s:0 subs.01.srt -c copy -map 0:s:1 subs.02.srt
```

The Windows/DOS counterpart for the Linux null device (/dev/
null) is NUL. This means that you should replace all instances of 2> /
dev/null in this book with 2> NUL. This construct is used to prevent the
commands from displaying text messages on the screen. ffmpeg outputs
all its messages to standard error, which happens to be the screen. In case
it outputs something to standard output, which also happens to be screen,
and has to be blocked, the Linux remedy is to use > /dev/null. To do the
same on your Windows computer, you will have to use > NUL instead.



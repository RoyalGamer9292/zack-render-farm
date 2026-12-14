# GitHub Actions Blender render farm
1. Create PUBLIC repo, push: scene.blend + .github/workflows/render.yml
2. Actions tab -> Blender Render Farm -> Run workflow (frames + chunks)
3. Download frame artifacts, join: ffmpeg -framerate 30 -i frame_%04d.png -i voiceover.mp3 -c:v libx264 -pix_fmt yuv420p out.mp4
4. After render: Settings -> General -> Danger Zone -> Change visibility -> Private.
   NOTE: anyone could clone/fork while public; forks stay public. Render fast, flip private immediately.

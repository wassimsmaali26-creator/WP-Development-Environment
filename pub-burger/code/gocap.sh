export LIBGL_ALWAYS_SOFTWARE=1
g(){ STEP=$1 timeout 1500 xvfb-run -a -s "-screen 0 2400x1412x24 +extension GLX" blender --factory-startup --window-geometry 0 0 2400 1412 bl/scene.blend --python cap.py > bl/g_$1.log 2>&1; }
(g forme; g matiere) & (g vue; g camera; g lumiere) & wait; echo FINI > bl/fini

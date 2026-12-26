import bpy
p = bpy.context.preferences.addons['cycles'].preferences
for t in ('OPTIX', 'CUDA'):
    try: p.compute_device_type = t; p.refresh_devices(); g = [d.name for d in p.devices if d.type == t]
    except Exception as e: print(t, 'not available:', e); continue
    if g: print('GPU FOUND:', ', '.join(g), 'using', t); break
else: print('NO NVIDIA GPU FOUND. Update the NVIDIA driver, then run setup again.')

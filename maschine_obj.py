import torch
from point_e.diffusion.configs import DIFFUSION_CONFIGS, diffusion_from_config
from point_e.diffusion.sampler import PointCloudSampler
from point_e.models.configs import MODEL_CONFIGS, model_from_config
from point_e.util.pc_to_mesh import marching_cubes_mesh
import trimesh

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

# Load models
print("Loading models...")
base_name = 'base40M'
base_model = model_from_config(MODEL_CONFIGS[base_name], device)
base_model.eval()
base_diffusion = diffusion_from_config(DIFFUSION_CONFIGS[base_name])

up_name = 'upsample'
up_model = model_from_config(MODEL_CONFIGS[up_name], device)
up_model.eval()
up_diffusion = diffusion_from_config(DIFFUSION_CONFIGS[up_name])

sampler = PointCloudSampler(
    device=device,
    models=[base_model, up_model],
    diffusions=[base_diffusion, up_diffusion],
    num_points=[1024, 4096 - 1024],
    aux_channels=['R', 'G', 'B'],
    guidance_scale=[3.0, 3.0]
)

# Prompt for the Maschine
prompt = "Native Instruments Maschine MK3 MIDI drum machine, black, RGB pads, detailed"

print("Generating point cloud...")
samples = None
for x in sampler.sample_batch_progressive(batch_size=1, model_kwargs=dict(texts=[prompt])):
    samples = x

pc = samples['point_clouds'][0]
print("Converting to mesh...")
mesh = marching_cubes_mesh(pc, 128)

# Save OBJ
mesh.export("maschine.obj")
print("Saved maschine.obj")
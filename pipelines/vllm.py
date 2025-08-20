from vllm import LLM, SamplingParams
from vllm.sampling_params import GuidedDecodingParams
import torch

from utils.utils import read_json

class InferEngine:
    def __init__(self, config_path='config/config.json', dtype=torch.float16) -> None:
        self.args = read_json(config_path)
    
    def load_models(
        self, model_name="", gpu_shard=1, 
        max_model_len=8192, gpu_mem_usage=0.95, image_limit=5,
    ):
        pass
    
    def generate(self, images, prompt, model=None):
        pass
import typer
from vllm import LLM, SamplingParams
from transformers import AutoProcessor, AutoModelForImageTextToText
from PIL import Image
from pathlib import Path

app = typer.Typer(pretty_exceptions_enable=False)

@app.command()
def main(
    dataset_name:Path=typer.Option('../dataset/samples_doc/image'),
    model_name:str=typer.Option('../models/LFM2-VL-1.6B'),
):
    dataset = list(dataset_name.glob("*.jpg"))
    model = AutoModelForImageTextToText.from_pretrained(
        model_name,
        device_map="auto",
        torch_dtype="bfloat16",
        trust_remote_code=True
    )
    processor = AutoProcessor.from_pretrained(model_name, trust_remote_code=True)
    print(model)

if __name__ == "__main__":
    app()
from transformers import AutoModelForCausalLM
from transformers import AutoTokenizer
import torch

model = AutoModelForCausalLM.from_pretrained("gpt2")
tokenizer = AutoTokenizer.from_pretrained("gpt2")

input_ids = tokenizer.encode("Roses are red, and violets are blue")

input_tensor = torch.tensor([input_ids])

outputs = model(input_tensor)

next_token_logits = outputs.logits[0, -1]

print(next_token_logits.shape)
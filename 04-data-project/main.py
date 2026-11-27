from transformers import AutoModelForCausalLM
from transformers import AutoTokenizer
import torch

model = AutoModelForCausalLM.from_pretrained("gpt2")
tokenizer = AutoTokenizer.from_pretrained("gpt2")

input_ids = tokenizer.encode("Roses are red, and violets are blue")

for steps in range(20):

    input_tensor = torch.tensor([input_ids])

    outputs = model(input_tensor)

    next_token_logits = outputs.logits[0, -1]

    next_token_probs = torch.softmax(next_token_logits, dim=0)

    top_probs, top_ids = torch.topk(next_token_probs, 5)


    for token_id, token_prob in zip(top_ids, top_probs):

        token_text = tokenizer.decode(token_id)

        print (f"{token_prob:0%} {token_text}")

    input_ids.append(top_ids[0].item())

print(tokenizer.decode(input_ids))
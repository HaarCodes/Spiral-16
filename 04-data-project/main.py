from transformers import AutoModelForCausalLM
from transformers import AutoTokenizer
import torch
import csv

model = AutoModelForCausalLM.from_pretrained("gpt2")
tokenizer = AutoTokenizer.from_pretrained("gpt2")

input_ids = tokenizer.encode("Roses are red, and violets are blue")

with open("predictions.csv", "w", newline="") as file:

    writer = csv.writer(file)
    writer.writerow(["round", "rank", "token", "probability", "kept"])

    for steps in range(20):

        input_tensor = torch.tensor([input_ids])

        outputs = model(input_tensor)

        next_token_logits = outputs.logits[0, -1]

        next_token_probs = torch.softmax(next_token_logits, dim=0)

        top_probs, top_ids = torch.topk(next_token_probs, 5)

        print()
        print("---------------------")
        print(f"Round {steps + 1}")
        print()
        print("Probability   Prediction     Text with prediction")
        print()

        current_text = tokenizer.decode(input_ids)
        current_text = current_text.replace("\n", "[newline]")

        rank = 0

        for token_id, token_prob in zip(top_ids, top_probs):

            rank = rank + 1

            token_text = tokenizer.decode(token_id)

            token_text = token_text.replace("\n", "[newline]")

            print (f"{token_prob:<14.2%}{token_text:<15}{current_text + token_text}")

            writer.writerow([steps + 1, rank, token_text, token_prob.item(), rank == 1])

        input_ids.append(top_ids[0].item())

        print() 
        kept = tokenizer.decode(input_ids)
        kept = kept.replace("\n", "[newline]")
        print(f"Kept: {kept}")

    print()
    print("---------------------------------------------")
    print()
    print(tokenizer.decode(input_ids))
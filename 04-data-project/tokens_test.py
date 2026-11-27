# Shows you sample example of turning words into tokens

from transformers import AutoTokenizer

gpt2 = AutoTokenizer.from_pretrained("gpt2")

sentence = gpt2.encode(" I walked along the hidden path and thought I looked up and saw a spiral-16 heptexor ")

print(sentence)
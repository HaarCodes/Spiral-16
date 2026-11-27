import csv
with open("predictions.csv", "r") as file:

    reader = csv.DictReader(file)
    kept_probs = []
    lowest_prob = 1.0
    lowest_round = None
    all_rows = []

    for row in reader:

        all_rows.append(row)

        if row["kept"] == "True":
            kept_probs.append(float(row["probability"]))

            if float(row["probability"]) < lowest_prob:
                lowest_prob = float(row["probability"])
                lowest_round = row["round"]

    average = sum(kept_probs) / len(kept_probs)
    print(f"Average confidence: {average:.2%}")
    print(f"Least sure: round {lowest_round} at {lowest_prob:.2%}")

    for row in all_rows:
        if row["round"] == lowest_round:
            print(f" {row['token']} {float(row['probability']):.2%}")
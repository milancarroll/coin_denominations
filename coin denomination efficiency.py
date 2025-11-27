denomination = input("Enter a coin denomination (in cents) or type \"go\": ")
num_denom = 0
list_of_denoms = []

while True:
    if denomination == "go" or denomination == "Go":
        break
    num_denom += 1
    list_of_denoms.append(int(denomination))
    denomination = input("Enter another coin denomination (in cents) or type \"go\": ")

    if denomination == "go" or denomination == "Go":
        list_of_denoms.sort()
        list_of_denoms.reverse()
        print(list_of_denoms)

list_of_min_coins = []

for i in range(0, 100, list_of_denoms[-1]): # for all amounts of change under a dollar
    min_coins = 0
    change = i
    for j in range(len(list_of_denoms)): # how many coins of all j denominations required to make i change
        if change // list_of_denoms[j] > 0:
            min_coins += (change // list_of_denoms[j])
            change = change % list_of_denoms[j]
            
    list_of_min_coins.append(min_coins)
    print(i, "cents requires", min_coins, "coins")

average_coins = round(sum(list_of_min_coins) / len(list_of_min_coins), 2)

print("Average number of required coins:", average_coins)

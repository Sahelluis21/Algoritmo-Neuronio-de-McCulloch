def neuron(inputs, weights, threshold):
    soma = sum(i * w for i, w in zip(inputs, weights))
    return 1 if soma >= threshold else 0

def xor(x1, x2):
    # Camada intermediária
    n1 = neuron([x1, x2], [1, 1], 1)  # OR
    n2 = neuron([x1, x2], [1, 1], 2)  # AND
    
    # Saída final: N1 AND (NOT N2)
    n2_not = 1 - n2
    saida = neuron([n1, n2_not], [1, 1], 2)  # AND final
    return saida

# Teste da porta XOR
for x1 in [0,1]:
    for x2 in [0,1]:
        print(f"{x1} XOR {x2} = {xor(x1, x2)}")

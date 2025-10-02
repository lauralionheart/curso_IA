#el teorema de bayes permite actualizar nuestras creencias sobre un evento a medida que obtenemos nueva evidencia

#una enfermedad afecta al 1% de la poblacion
#una prueba es 95% precisa para individuos enfermos y 90% precisa para individuos no enfermos
#encontrar la probabilidad de tener la enfermedad dado un resultado positivo en la prueba

def bayes_theorem(prior, sensitivity, specificity):
    evidence = (sensitivity * prior) + ((1-specificity) * (1 - prior)) # la evidencia es la probabilidad total de que la prubea de un resultado positivo ya sea un verdadero positivo o un falso positivo

    posterior = (sensitivity * prior) / evidence # formula de bayes
    return posterior

prior = 0.01 #1% prevalence
sensitivity = 0.95 # true positive rate
specificity = 0.90 # true negative rate

posterior = bayes_theorem(prior, sensitivity, specificity)
print("Probability of Disease Given Positive Test: ", posterior)

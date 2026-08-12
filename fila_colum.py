for aula in range(1,4):
    sum=0
    for estudiante in range(1,6):
        print(f"ingrese nota del estudiante {estudiante}, del aula {aula}")
        nota=int(input(f"nota: "))
        sum=nota+sum
        prom=sum/5
    print(f"el promedio del aula es de:",{prom})
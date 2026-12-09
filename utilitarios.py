#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
utilitarios.py - Utilitários práticos em Python, num menu só.

Ferramentas incluídas:
  1 - Calculadora de IMC
  2 - Juros compostos
  3 - Gerador de senhas
  4 - Sorteio de números (estilo loteria)
  5 - Conversor de moedas (com a taxa que você informar)

Uso: python3 utilitarios.py
"""

import random
import string


def ler_numero(mensagem, tipo=float):
    while True:
        try:
            return tipo(input(mensagem))
        except ValueError:
            print("Valor inválido. Digite um número.")


def calculadora_imc():
    peso = ler_numero("Peso (kg): ")
    altura = ler_numero("Altura (m, ex.: 1.75): ")
    if altura <= 0:
        print("Altura inválida.")
        return
    imc = peso / (altura ** 2)
    if imc < 18.5:
        faixa = "abaixo do peso"
    elif imc < 25:
        faixa = "peso normal"
    elif imc < 30:
        faixa = "sobrepeso"
    else:
        faixa = "obesidade"
    print(f"IMC: {imc:.1f} -> {faixa}")


def juros_compostos():
    capital = ler_numero("Capital inicial (R$): ")
    taxa = ler_numero("Taxa de juros ao mês (%): ")
    meses = ler_numero("Quantidade de meses: ", int)
    montante = capital * (1 + taxa / 100) ** meses
    print(f"Montante após {meses} meses: R$ {montante:,.2f}")
    print(f"Juros ganhos: R$ {montante - capital:,.2f}")


def gerador_senha():
    tamanho = ler_numero("Tamanho da senha (ex.: 12): ", int)
    if tamanho < 4:
        print("Use pelo menos 4 caracteres.")
        return
    caracteres = string.ascii_letters + string.digits + "!@#$%&*"
    senha = "".join(random.choice(caracteres) for _ in range(tamanho))
    print(f"Senha gerada: {senha}")


def sorteio_numeros():
    qtd = ler_numero("Quantos números sortear? ", int)
    maior = ler_numero("Maior número do sorteio (ex.: 60): ", int)
    if qtd < 1 or maior < qtd:
        print("Valores inválidos: o maior número deve ser >= à quantidade.")
        return
    numeros = sorted(random.sample(range(1, maior + 1), qtd))
    print("Números sorteados:", " - ".join(f"{n:02d}" for n in numeros))


def conversor_moedas():
    valor = ler_numero("Valor em reais (R$): ")
    taxa = ler_numero("Taxa do dólar hoje (ex.: 5.10): ")
    if taxa <= 0:
        print("Taxa inválida.")
        return
    print(f"R$ {valor:,.2f} = US$ {valor / taxa:,.2f}")


OPCOES = {
    "1": ("Calculadora de IMC", calculadora_imc),
    "2": ("Juros compostos", juros_compostos),
    "3": ("Gerador de senhas", gerador_senha),
    "4": ("Sorteio de números", sorteio_numeros),
    "5": ("Conversor de moedas", conversor_moedas),
}


def main():
    while True:
        print("\n=== UTILITÁRIOS EM PYTHON ===")
        for chave, (nome, _) in OPCOES.items():
            print(f"{chave} - {nome}")
        print("0 - Sair")
        escolha = input("Escolha uma opção: ").strip()
        if escolha == "0":
            print("Até logo!")
            break
        if escolha in OPCOES:
            print(f"\n--- {OPCOES[escolha][0]} ---")
            OPCOES[escolha][1]()
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()

# Autômatos Celulares - Simulação da Gripe

Modelo SIR (Susceptíveis, Infectados, Recuperados) usando autômatos celulares para simulação da transmissão da gripe.

## Instalação

```bash
python3 -m pip install -r requirements.txt
```

## Uso

### Programa Principal

```bash
python3 main.py
```

### Demonstração Interativa

```bash
python3 main.py --demo
```

### Com Parâmetros Personalizados

```bash
python3 main.py --width 100 --height 100 --beta 0.03 --gamma 0.15
```

## Modelo SIR

### Estados

- **Susceptível (S)**: Indivíduos não infectados
- **Infectado (I)**: Indivíduos infectados com gripe
- **Recuperado (R)**: Indivíduos recuperados (imunes)

### Parâmetros`

- **β (beta)**: Taxa de transmissão da gripe
- **γ (gamma)**: Taxa de recuperação da gripe
- **R₀**: Número reprodutivo básico = β / γ

### Regras

- **S → I**: Infecção por contato com vizinhos infectados
- **I → R**: Recuperação após tempo de infecção

## Exemplos de Configuração

| Epidemia | β    | γ   | R₀  | Comportamento |
| -------- | ---- | --- | --- | ------------- |
| Leve     | 0.01 | 0.1 | 0.1 | Controlada    |
| Moderada | 0.02 | 0.1 | 0.2 | Moderada      |
| Severa   | 0.05 | 0.1 | 0.5 | Severa        |

## Saída de Exemplo

```
=== Simulação da Transmissão da Gripe ===
Estado inicial: S=2490 (99.6%), I=10 (0.4%), R=0 (0.0%)
Passo 50: S=2447 (97.9%), I=1 (0.0%), R=52 (2.1%)
Passo 100: S=2445 (97.8%), I=0 (0.0%), R=55 (2.2%)

=== ESTATÍSTICAS FINAIS ===
Susceptíveis: 2445 (97.8%)
Infectados: 0 (0.0%)
Recuperados: 55 (2.2%)
Pico de infectados: 19 indivíduos (passo 37)
R₀ = 0.200
```

## Requisitos

- Python 3.8+
- NumPy

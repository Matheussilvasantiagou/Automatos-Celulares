import argparse
import sys

from sir_model import SIRCellularAutomaton


def demo_console():
    print("=== Demonstração da Simulação da Transmissão da Gripe ===")
    
    # Cria um modelo SIR pequeno para demonstração
    model = SIRCellularAutomaton(20, 10, beta=0.02, gamma=0.1)
    model.initialize_population(initial_infected=3)
    
    print("Estado inicial:")
    print_grid(model.grid)
    
    for step in range(10):
        print(f"\nPasso {step + 1}:")
        model.step()
        print_grid(model.grid)
        stats = model.get_current_stats()
        total = sum(stats.values())
        print(f"S={stats['susceptible']} ({stats['susceptible']/total*100:.1f}%), "
              f"I={stats['infected']} ({stats['infected']/total*100:.1f}%), "
              f"R={stats['recovered']} ({stats['recovered']/total*100:.1f}%)")

def print_grid(grid):
    symbols = {0: '·', 1: '█', 2: '●'}  # Susceptível, Infectado, Recuperado
    for row in grid:
        for cell in row:
            print(symbols[cell], end="")
        print()

def main():
    parser = argparse.ArgumentParser(description="Autômatos Celulares - Simulação da Transmissão da Gripe")
    parser.add_argument("--demo", action="store_true", 
                       help="Executa demonstração em console")
    parser.add_argument("--width", type=int, default=50,
                       help="Largura da grade (padrão: 50)")
    parser.add_argument("--height", type=int, default=50,
                       help="Altura da grade (padrão: 50)")
    parser.add_argument("--beta", type=float, default=0.02,
                       help="Probabilidade de infecção (padrão: 0.02)")
    parser.add_argument("--gamma", type=float, default=0.1,
                       help="Probabilidade de recuperação (padrão: 0.1)")
    parser.add_argument("--steps", type=int, default=200,
                       help="Número de passos para simulação (padrão: 200)")
    
    args = parser.parse_args()
    
    if args.demo:
        demo_console()
    else:
        try:
            # Executa simulação básica
            print("=== Simulação da Transmissão da Gripe ===")
            print("Executando simulação básica...")
            
            # Cria modelo
            model = SIRCellularAutomaton(
                width=args.width,
                height=args.height,
                beta=args.beta,
                gamma=args.gamma
            )
            
            # Inicializa população
            model.initialize_population(initial_infected=10)
            
            # Executa simulação
            model.run_simulation(steps=args.steps, print_interval=0)
            
        except Exception as e:
            print(f"Erro inesperado: {e}")
            sys.exit(1)

if __name__ == "__main__":
    main() 
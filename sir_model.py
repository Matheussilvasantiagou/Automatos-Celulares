import time
from typing import Dict, Optional, Tuple

import numpy as np


class SIRCellularAutomaton:
    def __init__(self, width: int = 100, height: int = 100, 
                 beta: float = 0.02, gamma: float = 0.1):

        self.width = width
        self.height = height
        self.beta = beta
        self.gamma = gamma
        
        # Estados do modelo SIR
        self.SUSCEPTIBLE = 0
        self.INFECTED = 1
        self.RECOVERED = 2
        
        # Grade principal
        self.grid = np.zeros((height, width), dtype=int)
        
        # Contadores de tempo para cada célula
        self.infection_time = np.zeros((height, width), dtype=int)
        
        # Estatísticas
        self.stats = {
            'susceptible': [],
            'infected': [],
            'recovered': []
        }
    
    def initialize_population(self, initial_infected: int = 5):
        # Todos começam susceptíveis
        self.grid.fill(self.SUSCEPTIBLE)
        
        # Adiciona alguns infectados aleatoriamente
        infected_positions = np.random.choice(
            self.width * self.height, 
            size=initial_infected, 
            replace=False
        )
        
        for pos in infected_positions:
            row = pos // self.width
            col = pos % self.width
            self.grid[row, col] = self.INFECTED
            self.infection_time[row, col] = 0
    
    def count_infected_neighbors(self, row: int, col: int) -> int:

        count = 0
        
        # Verifica os 8 vizinhos
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                
                nr = row + dr
                nc = col + dc
                
                # Verifica limites da grade
                if 0 <= nr < self.height and 0 <= nc < self.width:
                    if self.grid[nr, nc] == self.INFECTED:
                        count += 1
        
        return count
    
    def step(self):

        # Cria uma cópia da grade atual
        new_grid = self.grid.copy()
        new_infection_time = self.infection_time.copy()
        
        # Atualiza cada célula
        for row in range(self.height):
            for col in range(self.width):
                current_state = self.grid[row, col]
                
                if current_state == self.SUSCEPTIBLE:
                    # Verifica se será infectado
                    infected_neighbors = self.count_infected_neighbors(row, col)
                    if infected_neighbors > 0:
                        infection_prob = 1 - (1 - self.beta) ** infected_neighbors
                        if np.random.random() < infection_prob:
                            new_grid[row, col] = self.INFECTED
                            new_infection_time[row, col] = 0
                
                elif current_state == self.INFECTED:
                    # Verifica se será recuperado
                    if np.random.random() < self.gamma:
                        new_grid[row, col] = self.RECOVERED
                    else:
                        new_infection_time[row, col] += 1
        
        # Atualiza a grade
        self.grid = new_grid
        self.infection_time = new_infection_time
        
        # Atualiza estatísticas
        self.update_stats()
    
    def update_stats(self):
        susceptible_count = np.sum(self.grid == self.SUSCEPTIBLE)
        infected_count = np.sum(self.grid == self.INFECTED)
        recovered_count = np.sum(self.grid == self.RECOVERED)
        
        self.stats['susceptible'].append(susceptible_count)
        self.stats['infected'].append(infected_count)
        self.stats['recovered'].append(recovered_count)
    
    def get_current_stats(self) -> Dict[str, int]:
        return {
            'susceptible': np.sum(self.grid == self.SUSCEPTIBLE),
            'infected': np.sum(self.grid == self.INFECTED),
            'recovered': np.sum(self.grid == self.RECOVERED)
        }
    
    def print_grid(self, step: int = 0):
        print(f"\n=== Simulação da Gripe - Passo {step} ===")
        print(f"Grade {self.width}x{self.height}")
        
        symbols = {0: '·', 1: '█', 2: '●'}  # Susceptível, Infectado, Recuperado
        
        for row in range(min(20, self.height)):  # Mostra apenas as primeiras 20 linhas
            for col in range(min(50, self.width)):  # Mostra apenas as primeiras 50 colunas
                print(symbols[self.grid[row, col]], end="")
            print()
        
        if self.height > 20 or self.width > 50:
            print("... (grade truncada para visualização)")
        
        stats = self.get_current_stats()
        total = sum(stats.values())
        print(f"\nEstatísticas: S={stats['susceptible']} ({stats['susceptible']/total*100:.1f}%), "
              f"I={stats['infected']} ({stats['infected']/total*100:.1f}%), "
              f"R={stats['recovered']} ({stats['recovered']/total*100:.1f}%)")
    
    def run_simulation(self, steps: int = 200, print_interval: int = 50):
        print(f"Iniciando simulação da gripe com {steps} passos...")
        print(f"Parâmetros: β={self.beta} (taxa de transmissão), γ={self.gamma} (taxa de recuperação)")
        
        for step in range(steps):
            self.step()
            
            # Mostra progresso
            if step % 50 == 0:
                stats = self.get_current_stats()
                total = sum(stats.values())
                print(f"Passo {step}: S={stats['susceptible']} ({stats['susceptible']/total*100:.1f}%), "
                      f"I={stats['infected']} ({stats['infected']/total*100:.1f}%), "
                      f"R={stats['recovered']} ({stats['recovered']/total*100:.1f}%)")
            
            # Imprime a grade periodicamente
            if print_interval > 0 and step % print_interval == 0:
                self.print_grid(step)
        
        print("Simulação da gripe concluída!")
        self.print_final_stats()
    
    def print_final_stats(self):
        if not self.stats['susceptible']:
            print("Nenhuma estatística disponível. Execute a simulação primeiro.")
            return
        
        print("\n=== ESTATÍSTICAS FINAIS DA SIMULAÇÃO DA GRIPE ===")
        
        # Estatísticas finais
        final_stats = self.get_current_stats()
        total = sum(final_stats.values())
        
        print(f"População final:")
        print(f"  - Susceptíveis: {final_stats['susceptible']} ({final_stats['susceptible']/total*100:.1f}%)")
        print(f"  - Infectados: {final_stats['infected']} ({final_stats['infected']/total*100:.1f}%)")
        print(f"  - Recuperados: {final_stats['recovered']} ({final_stats['recovered']/total*100:.1f}%)")
        
        # Análise temporal
        if len(self.stats['infected']) > 0:
            peak_infected = max(self.stats['infected'])
            peak_step = self.stats['infected'].index(peak_infected)
            
            print(f"\nAnálise temporal:")
            print(f"  - Pico de infectados: {peak_infected} indivíduos (passo {peak_step})")
            print(f"  - Duração da simulação: {len(self.stats['susceptible'])} passos")
            
            # Calcula R₀
            if self.gamma > 0:
                R0 = self.beta / self.gamma
                print(f"  - R₀ = {R0:.3f}")
        
        print(f"\nParâmetros utilizados:")
        print(f"  - β (taxa de transmissão): {self.beta}")
        print(f"  - γ (taxa de recuperação): {self.gamma}")
        print(f"  - Tamanho da grade: {self.width}x{self.height}")


def main():
    print("=== Simulação da Transmissão da Gripe - Autômato Celular ===")
    print("Modelo SIR para simulação epidemiológica da gripe")
    print()
    
    # Cria o modelo
    model = SIRCellularAutomaton(
        width=50, height=50,
        beta=0.02, gamma=0.1
    )
    
    # Inicializa a população
    model.initialize_population(initial_infected=10)
    
    print("Estado inicial:")
    stats = model.get_current_stats()
    total = sum(stats.values())
    print(f"S={stats['susceptible']} ({stats['susceptible']/total*100:.1f}%), "
          f"I={stats['infected']} ({stats['infected']/total*100:.1f}%), "
          f"R={stats['recovered']} ({stats['recovered']/total*100:.1f}%)")
    
    # Executa a simulação
    model.run_simulation(steps=200, print_interval=0)  # Sem imprimir grade durante simulação


if __name__ == "__main__":
    main() 
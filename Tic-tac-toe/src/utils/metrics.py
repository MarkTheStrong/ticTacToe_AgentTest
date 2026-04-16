import os
import json
import time
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

class MetricsCollector:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(MetricsCollector, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if not self._initialized:
            self._initialized = True
            self.reset()
            
            
            os.makedirs("results/metrics", exist_ok=True)
            os.makedirs("results/visualizations", exist_ok=True)
            #creates the directiories if they dont exist
    

    # resets all the metrics
    def reset(self):
        self.algorithm_stats = {
            'minimax': {'nodes_evaluated': 0, 'execution_time': 0, 'move_times': []},
            'alphabeta': {'nodes_evaluated': 0, 'execution_time': 0, 'move_times': [], 'pruned_branches': 0},
            'gemini': {'nodes_evaluated': 0, 'execution_time': 0, 'move_times': []},
        }
        self.benchmark_results = {}
    

    """---------------------------
    Name: record_algorithm_stats
    Params: 
        algorithm (str) -  The algorithm name ('minimax', 'alphabeta', or 'gemini')
        nodes_evaluated - Number of nodes evaluated
        execution_time - Execution time in seconds
    Desc: Record algorithm statistics
    ---------------------------"""
    def record_algorithm_stats(self, algorithm, nodes_evaluated, execution_time):
        if algorithm in self.algorithm_stats:
            self.algorithm_stats[algorithm]['nodes_evaluated'] += nodes_evaluated
            self.algorithm_stats[algorithm]['execution_time'] += execution_time
    

    """---------------------------
    Name: record_move_time
    Params: 
        algorithm (str) -  The algorithm name ('minimax', 'alphabeta', or 'gemini')
        time_taken - Time taken for the move in seconds
    Desc: Record time taken for a move
    ---------------------------"""
    def record_move_time(self, algorithm, time_taken):
        if algorithm in self.algorithm_stats:
            self.algorithm_stats[algorithm]['move_times'].append(time_taken)
    

    """---------------------------
    Name: record_pruned_branches
    Params: 
        algorithm (str) -  The algorithm name ('minimax', 'alphabeta', or 'gemini')
        pruned_branches - Number of pruned branches
    Desc: Record number of pruned branches
    ---------------------------"""
    def record_pruned_branches(self, algorithm, pruned_branches):
        if algorithm in self.algorithm_stats and 'pruned_branches' in self.algorithm_stats[algorithm]:
            self.algorithm_stats[algorithm]['pruned_branches'] += pruned_branches
    

    """---------------------------
    Name: get_nodes_evaluated
    Params: 
        algorithm (str) -  The algorithm name ('minimax', 'alphabeta', or 'gemini')
    Returns:
        int - Number of nodes evaluated
    Desc: Get the number of nodes evaluated by an algorithm
    ---------------------------"""
    def get_nodes_evaluated(self, algorithm):
        if algorithm in self.algorithm_stats:
            return self.algorithm_stats[algorithm]['nodes_evaluated']
        return 0
    
    """---------------------------
    Name: get_execution_time
    Params: 
            algorithm (str) -  The algorithm name ('minimax', 'alphabeta', or 'gemini')
    Returns:
        float -  time in seconds
    Desc: Get the execution time of an algorithm
    ---------------------------"""
    def get_execution_time(self, algorithm):
       
        if algorithm in self.algorithm_stats:
            return self.algorithm_stats[algorithm]['execution_time']
        return 0
    


    """---------------------------
    Name: get_pruned_branches
    Params: 
            algorithm (str) -  The algorithm name ('minimax', 'alphabeta', or 'gemini')
    Returns:
            int - Number of pruned branches
    Desc: Get the number of pruned branches
    ---------------------------"""
    def get_pruned_branches(self, algorithm):
        if algorithm in self.algorithm_stats and 'pruned_branches' in self.algorithm_stats[algorithm]:
            return self.algorithm_stats[algorithm]['pruned_branches']
        return 0
    

    # save metrics to a file
    def save_to_file(self, filename):
        with open(filename, 'w') as f:
            json.dump(self.algorithm_stats, f, indent=4)
    
    
    # save benchmark results to a file
    def save_benchmark_results(self, filename):
        self.benchmark_results = self.algorithm_stats
        with open(filename, 'w') as f:
            json.dump(self.benchmark_results, f, indent=4)
    

    """---------------------------
    Name: generate_comparative_charts
    Desc: 
         gen comparative charts for visualization
    ---------------------------"""
    def generate_comparative_charts(self):
        
        os.makedirs("results/visualizations", exist_ok=True)
        #create if they dont exist
        
        

        if not self.algorithm_stats['minimax']['move_times'] and not self.algorithm_stats['alphabeta']['move_times']:
            #only makes chart if data present
            return
        
        
        algorithms = []
        nodes_evaluated = []
        execution_times = []
        avg_move_times = []
        #prep data
        
        for alg, stats in self.algorithm_stats.items():
            if stats['nodes_evaluated'] > 0:
                algorithms.append(alg)
                nodes_evaluated.append(stats['nodes_evaluated'])
                execution_times.append(stats['execution_time'])
                avg_move_times.append(sum(stats['move_times']) / len(stats['move_times']) if stats['move_times'] else 0)
                # adds data



        #------------------------
        # Chart 1: Nodes Evaluated ----------------------------------------
        #------------------------


        plt.figure(figsize=(10, 6))
        plt.bar(algorithms, nodes_evaluated)
        plt.title('Nodes Evaluated Comparison')
        plt.xlabel('Algorithm')
        plt.ylabel('Number of Nodes')
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.savefig('results/visualizations/nodes_evaluated_comparison.png')
        plt.close()
        
        #------------------------
        # Chart 2: Execution Time ----------------------------------------
        #------------------------

        plt.figure(figsize=(10, 6))
        plt.bar(algorithms, execution_times)
        plt.title('Execution Time Comparison')
        plt.xlabel('Algorithm')
        plt.ylabel('Time (seconds)')
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.savefig('results/visualizations/execution_time_comparison.png')
        plt.close()
        
        #------------------------
        # Chart 3: Average Move Time ----------------------------------------
        #------------------------

        plt.figure(figsize=(10, 6))
        plt.bar(algorithms, avg_move_times)
        plt.title('Average Move Time Comparison')
        plt.xlabel('Algorithm')
        plt.ylabel('Time (seconds)')
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.savefig('results/visualizations/avg_move_time_comparison.png')
        plt.close()
        
        
        #------------------------
        # Chart 4: Alpha-Beta Pruning Efficiency (if pruning was used) ----------------------------------------
        #------------------------

        if 'pruned_branches' in self.algorithm_stats['alphabeta']:
            pruned = self.algorithm_stats['alphabeta']['pruned_branches']
            evaluated = self.algorithm_stats['alphabeta']['nodes_evaluated']
            
            
            if evaluated > 0:
                labels = ['Evaluated Nodes', 'Pruned Branches']
                sizes = [evaluated, pruned]
                #only creates if data is present
                
                plt.figure(figsize=(8, 8))
                plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
                plt.axis('equal')
                plt.title('Alpha-Beta Pruning Efficiency')
                plt.savefig('results/visualizations/alphabeta_pruning_efficiency.png')
                plt.close()
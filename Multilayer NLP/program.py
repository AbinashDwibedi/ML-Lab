import numpy as np
from graphviz import Digraph # Import the new library

# --- Part 1: The Basic MLP Components (Unchanged) ---

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def sigmoid_derivative(x):
    return x * (1 - x)

class BasicMLP:
    def __init__(self, input_size, hidden_size, output_size):
        self.weights_input_hidden = np.random.uniform(size=(input_size, hidden_size))
        self.weights_hidden_output = np.random.uniform(size=(hidden_size, output_size))
        self.bias_hidden = np.zeros((1, hidden_size))
        self.bias_output = np.zeros((1, output_size))
        # Store the architecture
        self.layer_sizes = [input_size, hidden_size, output_size]

    def forward_pass(self, X):
        # ... (rest of the class is the same as before)
        hidden_layer_input = np.dot(X, self.weights_input_hidden) + self.bias_hidden
        hidden_layer_output = sigmoid(hidden_layer_input)
        output_layer_input = np.dot(hidden_layer_output, self.weights_hidden_output) + self.bias_output
        predicted_output = sigmoid(output_layer_input)
        return hidden_layer_output, predicted_output

    def backward_pass(self, X, y, hidden_layer_output, predicted_output, learning_rate):
        output_error = y - predicted_output
        output_delta = output_error * sigmoid_derivative(predicted_output)
        hidden_layer_error = output_delta.dot(self.weights_hidden_output.T)
        hidden_layer_delta = hidden_layer_error * sigmoid_derivative(hidden_layer_output)
        self.weights_hidden_output += hidden_layer_output.T.dot(output_delta) * learning_rate
        self.bias_output += np.sum(output_delta, axis=0, keepdims=True) * learning_rate
        self.weights_input_hidden += X.T.dot(hidden_layer_delta) * learning_rate
        self.bias_hidden += np.sum(hidden_layer_delta, axis=0, keepdims=True) * learning_rate

    def train(self, X, y, epochs, learning_rate):
        for epoch in range(epochs):
            hidden_output, predicted_output = self.forward_pass(X)
            self.backward_pass(X, y, hidden_output, predicted_output, learning_rate)
            if (epoch % 1000) == 0:
                loss = np.mean(np.square(y - predicted_output))
                print(f"Epoch: {epoch}, Loss: {loss:.4f}")

    def predict(self, X):
        _, prediction = self.forward_pass(X)
        return prediction

# --- Part 2: NEW Visualization Function for Architecture ---

def visualize_mlp_architecture(layer_sizes, filename="mlp_architecture"):
    """
    Generates a visual representation of the MLP architecture using Graphviz.
    
    Args:
        layer_sizes (list): A list of integers representing the number of neurons in each layer.
        filename (str): The name of the output file (without extension).
    """
    dot = Digraph(comment='MLP Architecture')
    dot.attr('node', shape='circle', style='filled', color='skyblue')
    dot.attr('graph', rankdir='LR') # LR = Left to Right layout

    # Create nodes for each neuron in each layer
    for i, size in enumerate(layer_sizes):
        layer_name = f'layer_{i}'
        # Create a subgraph to align nodes in the same layer
        with dot.subgraph(name=layer_name) as c:
            c.attr(rank='same')
            for j in range(size):
                node_name = f'L{i}_N{j}'
                label_prefix = ""
                if i == 0:
                    label_prefix = "Input"
                elif i == len(layer_sizes) - 1:
                    label_prefix = "Output"
                else:
                    label_prefix = "Hidden"
                c.node(node_name, f'{label_prefix}\nNeuron {j+1}')

    # Create edges (connections) between layers
    for i in range(len(layer_sizes) - 1):
        for j in range(layer_sizes[i]):
            for k in range(layer_sizes[i+1]):
                from_node = f'L{i}_N{j}'
                to_node = f'L{i+1}_N{k}'
                dot.edge(from_node, to_node)

    # Render the graph to a file (e.g., mlp_architecture.png)
    dot.render(filename, view=True, format='png', cleanup=True)
    print(f"Architecture diagram saved as '{filename}.png'")

# --- Part 3: Main Execution Block ---

if __name__ == "__main__":
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    y = np.array([[0], [1], [1], [0]])
    
    mlp = BasicMLP(input_size=2, hidden_size=4, output_size=1)
    
    # --- Visualize the initial, untrained architecture ---
    print("Visualizing the MLP architecture...")
    visualize_mlp_architecture(mlp.layer_sizes)
    
    print("\nStarting training...")
    mlp.train(X, y, epochs=10000, learning_rate=0.1)
    print("Training complete.\n")
    
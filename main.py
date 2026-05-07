import random
import matplotlib.pyplot as plt

class RainfallPredictor:
    def __init__(self):
        self.rainfall_data = []

    def generate_rainfall_data(self, days):
        for _ in range(days):
            rainfall = round(random.uniform(0, 100), 2)
            self.rainfall_data.append(rainfall)

    def predict_rainfall(self, days_ahead):
        predicted_rainfall = []
        for _ in range(days_ahead):
            predicted_rainfall.append(round(random.uniform(0, 100), 2))
        return predicted_rainfall

    def plot_rainfall_data(self):
        plt.plot(self.rainfall_data)
        plt.xlabel('Days')
        plt.ylabel('Rainfall (mm)')
        plt.title('Rainfall Data')
        plt.show()

class WeatherSimulator:
    def __init__(self):
        self.predictor = RainfallPredictor()

    def run_simulation(self, days):
        self.predictor.generate_rainfall_data(days)
        predicted_rainfall = self.predictor.predict_rainfall(7)
        self.predictor.plot_rainfall_data()
        return predicted_rainfall

simulator = WeatherSimulator()
simulator.run_simulation(30)
print(simulator.predictor.rainfall_data)
predicted_rainfall = simulator.predictor.predict_rainfall(7)
print(predicted_rainfall)

def calculate_average_rainfall(rainfall_data):
    return sum(rainfall_data) / len(rainfall_data)

average_rainfall = calculate_average_rainfall(simulator.predictor.rainfall_data)
print('Average rainfall:', average_rainfall)

def calculate_max_rainfall(rainfall_data):
    return max(rainfall_data)

max_rainfall = calculate_max_rainfall(simulator.predictor.rainfall_data)
print('Max rainfall:', max_rainfall)

def calculate_min_rainfall(rainfall_data):
    return min(rainfall_data)

min_rainfall = calculate_min_rainfall(simulator.predictor.rainfall_data)
print('Min rainfall:', min_rainfall)

plt.figure(figsize=(10,6))
plt.plot(simulator.predictor.rainfall_data, label='Actual Rainfall')
plt.plot([average_rainfall]*len(simulator.predictor.rainfall_data), label='Average Rainfall')
plt.xlabel('Days')
plt.ylabel('Rainfall (mm)')
plt.title('Rainfall Data')
plt.legend()
plt.show()
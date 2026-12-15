# ======================## Section 3. Homework: Data Analysis System =====================#


from abc import ABC, abstractmethod
import math


class DataProcessor(ABC):
    """Abstract base class for numerical data analysis processors."""

    def __init__(self, data):
        for value in data:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError(f"All data points must be numeric, got {type(value).__name__}.")
        self.data = list(data)

    @abstractmethod
    def process(self):
        """Execute the processor's primary computation."""
        pass

    @abstractmethod
    def summary(self):
        """Display a summary of the dataset and processing results."""
        pass

    # Shared descriptive helpers (reused by child classes)
    def calculate_sum(self):
        return sum(self.data)

    def calculate_mean(self):
        if len(self.data) == 0:
            return 0.0
        return self.calculate_sum() / len(self.data)

    def calculate_min(self):
        if len(self.data) == 0:
            return None
        return min(self.data)

    def calculate_max(self):
        if len(self.data) == 0:
            return None
        return max(self.data)

    # Part E: Special Methods
    def __str__(self):
        return f"{self.__class__.__name__}(size={len(self)}, data={self.data})"

    def __len__(self):
        return len(self.data)

    def __add__(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return NotImplemented
        return self.__class__([x + value for x in self.data])

    def __radd__(self, value):
        return self.__add__(value)

    def __mul__(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return NotImplemented
        return self.__class__([x * value for x in self.data])

    def __rmul__(self, value):
        return self.__mul__(value)


class NumericalProcessor(DataProcessor):
    """Processes numerical data including min-max normalization."""

    def __init__(self, data):
        super().__init__(data)
        self.normalized_data = []

    def normalize(self):
        """Scale data into the [0, 1] range using min-max normalization."""
        if len(self.data) == 0:
            return []
        min_val = self.calculate_min()
        max_val = self.calculate_max()
        span = max_val - min_val
        if span == 0:
            return [0.0 for _ in self.data]
        return [round((x - min_val) / span, 4) for x in self.data]

    def process(self):
        self.normalized_data = self.normalize()
        return {
            "sum": self.calculate_sum(),
            "min": self.calculate_min(),
            "max": self.calculate_max(),
            "normalized": self.normalized_data,
        }

    def summary(self):
        if not self.normalized_data and len(self.data) > 0:
            self.normalized_data = self.normalize()
        print("--- Numerical Processor Summary ---")
        print(f"Data Points ({len(self)}): {self.data}")
        print(f"Sum        : {self.calculate_sum()}")
        print(f"Minimum    : {self.calculate_min()}")
        print(f"Maximum    : {self.calculate_max()}")
        print(f"Normalized : {self.normalized_data}\n")


class StatisticalProcessor(DataProcessor):
    """Calculates descriptive statistics for a numerical dataset."""

    def __init__(self, data):
        super().__init__(data)
        self.stats = {}

    def calculate_std_dev(self):
        """Calculate population standard deviation."""
        if len(self.data) == 0:
            return 0.0
        mean_val = self.calculate_mean()
        variance = sum((x - mean_val) ** 2 for x in self.data) / len(self.data)
        return math.sqrt(variance)

    def process(self):
        self.stats = {
            "count": len(self),
            "sum": self.calculate_sum(),
            "mean": round(self.calculate_mean(), 4),
            "min": self.calculate_min(),
            "max": self.calculate_max(),
            "std_dev": round(self.calculate_std_dev(), 4),
        }
        return self.stats

    def summary(self):
        if not self.stats:
            self.process()
        print("--- Statistical Processor Summary ---")
        print(f"Data Points ({len(self)}): {self.data}")
        print(f"Sum      : {self.stats['sum']}")
        print(f"Mean     : {self.stats['mean']}")
        print(f"Min      : {self.stats['min']}")
        print(f"Max      : {self.stats['max']}")
        print(f"Std Dev  : {self.stats['std_dev']}\n")


# Part D: Polymorphism
def run_processor(processor):
    """Run process() and summary() polymorphically on any DataProcessor."""
    result = processor.process()
    processor.summary()
    return result


# Verification of all Expected Features
print("========== DATA ANALYSIS SYSTEM ==========")
dataset = [10, 20, 30, 40, 50]

num_proc = NumericalProcessor(dataset)
stat_proc = StatisticalProcessor(dataset)

# Test print() and len()
print("Object representation (__str__):")
print(" ", num_proc)
print(" ", stat_proc)
print(f"Dataset size via len(): {len(num_proc)}\n")

# Test polymorphic function calls
for proc in [num_proc, stat_proc]:
    run_processor(proc)

# Test + and * operators (original objects remain unchanged)
print("--- Operator Overloading Tests ---")
shifted = num_proc + 5
scaled = stat_proc * 2
print("Original NumericalProcessor :", num_proc)
print("After num_proc + 5          :", shifted)
print("Original StatisticalProcessor:", stat_proc)
print("After stat_proc * 2         :", scaled)
print()
run_processor(scaled)

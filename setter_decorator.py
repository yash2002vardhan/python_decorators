# Works with @property to let you set a value with validation or extra logic. When someone assigns a value, your code runs first.
class Temperature:
    def __init__(self):
        self._celsius = 0
    
    @property
    def celsius(self):
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value

t = Temperature()
t.celsius = 25   # This calls the setter method
print(t.celsius)
t.celsius = -300  # Raises an error!

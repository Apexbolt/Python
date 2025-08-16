class TimeWithProperties:
    def __init__(self, second, minute, hour):
        self.__second = second
        self.__minute = minute
        self.__hour = hour

    @property
    def second(self):
         return self.__second

    @second.setter
    def second(self, value):
        if not 0 <= value <= 59:
            raise ValueError("Second must be in range 0..59")
        self.__second = value

    @property
    def minute(self):
        return self.__minute

    @minute.setter
    def minute(self, value):
        if not 0 <= value <= 59:
            raise ValueError("Minute must be in range 0..59")
        self.__minute = value

    @property
    def hour(self):
        return self.__hour

    @hour.setter
    def hour(self, value):
        if not 0 <= value <= 23:
            raise ValueError("Hour must be in range 0..23")
        self.__hour = value



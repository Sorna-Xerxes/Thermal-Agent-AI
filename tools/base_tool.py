from abc import ABC, abstractmethod


class BaseTool(ABC):

    """
    Parent class for every AI Tool
    """

    def __init__(self, dataframe):

        self.df = dataframe

    @property
    @abstractmethod
    def name(self):

        pass

    @property
    @abstractmethod
    def description(self):

        pass

    @abstractmethod
    def run(self):

        pass
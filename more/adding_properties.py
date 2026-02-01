# Adding Properties

class Presenter():
    def __init__(self, name):
        # Constructor
        self.name = name    # Property

    @property
    def name(self):
        print('In the getter')
        return self.__name
    
    @name.setter
    def name(self, value):
        print('In the setter')
        # Cool Validation Here
        self.__name = value

presenter = Presenter('Chris')
presenter.name = 'Christopher'
print(presenter.name)
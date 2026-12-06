from copy import deepcopy


class History:
    def __init__(self):
        self.undo_stack = []
        self.redo_stack = []

    def save(self, data):
        self.undo_stack.append(deepcopy(data))
        self.redo_stack.clear()

    def undo(self, data):
        if self.undo_stack:
            self.redo_stack.append(deepcopy(data))
            return self.undo_stack.pop()
        return data

    def redo(self, data):
        if self.redo_stack:
            self.undo_stack.append(deepcopy(data))
            return self.redo_stack.pop()
        return data

    def reset(self):
        self.undo_stack.clear()
        self.redo_stack.clear()

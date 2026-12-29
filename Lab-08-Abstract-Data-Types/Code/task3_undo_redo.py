class TextEditor:
    def __init__(self):
        self.document = ""
        self.undo_stack = []
        self.redo_stack = []
    def write(self, text):
        self.document += text
        self.undo_stack.append(("write", text))
        self.redo_stack.clear()
    def delete(self, n_chars):
        deleted_text = self.document[-n_chars:]
        self.document = self.document[:-n_chars]
        self.undo_stack.append(("delete", deleted_text))
        self.redo_stack.clear()
    def undo(self):
        if len(self.undo_stack) == 0:
            print("Nothing to undo")
            return
        action, text = self.undo_stack.pop()
        if action == "write":
            self.document = self.document[:-len(text)]
        elif action == "delete":
            self.document += text

        self.redo_stack.append((action, text))
    def redo(self):
        if len(self.redo_stack) == 0:
            print("Nothing to redo")
            return
        action, text = self.redo_stack.pop()
        if action == "write":
            self.document += text
        elif action == "delete":
            self.document = self.document[:-len(text)]
        self.undo_stack.append((action, text))


editor = TextEditor()
editor.write("Hello")
editor.write(" World")
print("Document:", editor.document)
editor.undo()
print("After Undo:", editor.document)
editor.redo()
print("After Redo:", editor.document)
editor.delete(5)
print("After Delete:", editor.document)
editor.undo()
print("After Undo Delete:", editor.document)
editor.redo()
print("After Redo Delete:", editor.document)

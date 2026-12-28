"""Expose ANTLR stages separately for the lab interface."""
from main import (PlacementPrepLangLexer as Lexer, PlacementPrepLangParser as Parser,
                  InputStream, CommonTokenStream, StopOnError, InputError, Evaluator)


def branch(node):
    if not hasattr(node, 'getRuleIndex'):
        return node.getText()
    return [Parser.ruleNames[node.getRuleIndex()], [branch(c) for c in node.getChildren()]]


def analyse(source):
    lexer = Lexer(InputStream(source))
    stream = CommonTokenStream(lexer)
    parser = Parser(stream)
    for obj in (lexer, parser):
        obj.removeErrorListeners()
        obj.addErrorListener(StopOnError())
    data = dict(tokens=[], lexer='Not run', parser='Not run', result='No decision')
    stage = 'lexer'
    try:
        stream.fill()
        data['lexer'] = 'Tokenization successful'
        stage = 'parser'
        root = parser.program()
        data['parser'] = 'Syntax valid'
        data['tree'] = branch(root)
        data['raw'] = root.toStringTree(recog=parser)
        stage = 'result'
        data['result'] = Evaluator().visit(root)
    except InputError as exc:
        data[stage] = str(exc)
        data['result'] = str(exc)
    for token in stream.tokens:
        kind = {Lexer.NUM:'NUM', Lexer.STRING:'STRING', -1:'EOF'}.get(token.type)
        kind = kind or ('Delimiter' if token.text in '{}[],;' else 'Keyword')
        data['tokens'].append([token.line,token.column+1,kind,token.text])
    return data

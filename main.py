"""
Compilador SimpleLang - Integração do Analisador Léxico e Sintático
Disciplina: Autômatos e Compiladores

Este arquivo demonstra a integração completa entre o analisador léxico (scanner)
e o analisador sintático (parser) para a linguagem SimpleLang.
"""

from lexer import Lexer, LexicalError
from parser import Parser, print_ast
import sys


def analyze_code(source_code: str, show_tokens: bool = True, show_ast: bool = True):
    """
    Analisa o código fonte realizando análise léxica e sintática
    
    Args:
        source_code: Código fonte em SimpleLang
        show_tokens: Se True, exibe a tabela de tokens
        show_ast: Se True, exibe a árvore sintática
    """
    print("COMPILADOR SIMPLELANG")
    print("="*60)
    
    print("\nCÓDIGO FONTE:")
    print("-"*40)
    print(source_code)
    
    # ANÁLISE LÉXICA
    print("\n" + "="*60)
    print("ANÁLISE LÉXICA (SCANNER)")
    print("="*60)
    
    lexer = Lexer()
    
    try:
        tokens = lexer.tokenize(source_code)
        
        if show_tokens:
            lexer.print_tokens(tokens)
        
        print(f"\n✓ Análise léxica concluída com sucesso!")
        print(f"  Total de tokens gerados: {len(tokens) - 1}")  
        
        print("\n" + "="*60)
        print("FASE 2: ANÁLISE SINTÁTICA (PARSER)")
        print("="*60)
        
        parser = Parser(tokens)
        ast = parser.parse()
        
        if ast:
            print("✓ Análise sintática concluída com sucesso!")
            
            if show_ast:
                print("\nÁRVORE SINTÁTICA ABSTRATA (AST):")
                print("-"*40)
                print_ast(ast)
            
            print("\n" + "="*60)
            print("COMPILAÇÃO CONCLUÍDA COM SUCESSO!")
            print("="*60)
            
            return True, tokens, ast
        else:
            print("✗ Falha na análise sintática!")
            return False, tokens, None
            
    except LexicalError as e:
        print(f"✗ ERRO LÉXICO: {e}")
        return False, None, None


def main():
    """Função principal com exemplos de código"""
    
    # Código válido
    print("CÓDIGO VÁLIDO")
    print("="*60)
    
    valid_code = '''
    int main() {
        int contador = 0;
        float pi = 3.14159;
        string mensagem = "Olá Mundo";
        bool encontrado = false;
        
        if (contador < 10) {
            contador = contador + 1;
            encontrado = true;
        } else {
            contador = contador - 1;
        }
        
        while (contador > 0) {
            contador = contador - 1;
        }
        
        return contador;
    }
    '''
    
    success, tokens, ast = analyze_code(valid_code)
    
    if success:
        print("\n\nRELATÓRIO DE ANÁLISE:")
        print("-"*30)
        print("• Lexemas identificados corretamente")
        print("• Estrutura sintática válida")
        print("• Declarações de variáveis reconhecidas")
        print("• Estruturas de controle (if/else, while) válidas")
        print("• Expressões aritméticas e lógicas corretas")
    
    # Código com erro léxico
    print("\n\n" + "="*80)
    print("CÓDIGO COM ERRO LÉXICO")
    print("="*80)
    
    lexical_error_code = '''
    int main() {
        int x = 10@;  // Caracter inválido '@'
        return 0;
    }
    '''
    
    analyze_code(lexical_error_code, show_tokens=False, show_ast=False)
    
    # Código com erro sintático
    print("\n\n" + "="*80)
    print("CÓDIGO COM ERRO SINTÁTICO")
    print("="*80)
    
    syntax_error_code = '''
    int main() {
        int x = 10;
        if (x > 5 {  // Parêntese ')' ausente
            x = x + 1;
        }
        return 0;
    '''
    
    analyze_code(syntax_error_code, show_tokens=False, show_ast=False)
    
    # Expressões regulares utilizadas
    print("\n\n" + "="*80)
    print("EXPRESSÕES REGULARES UTILIZADAS NO ANALISADOR LÉXICO")
    print("="*80)
    print("• Identificadores:     [a-zA-Z_][a-zA-Z0-9_]*")
    print("• Números inteiros:    [0-9]+")
    print("• Números decimais:    [0-9]+\\.[0-9]+")
    print("• Strings:             \"([^\"\\\\]|\\\\.)*\"")
    print("• Comentários:         //.*")
    
    # Gramática
    print("\n\n" + "="*80)
    print("GRAMÁTICA LIVRE DE CONTEXTO - SimpleLang")
    print("="*80)
    grammar = '''
    programa ::= funcao_main
    funcao_main ::= INT MAIN LPAREN RPAREN bloco
    bloco ::= LBRACE declaracoes RBRACE
    declaracoes ::= declaracao declaracoes | ε
    declaracao ::= declaracao_variavel | comando_if | comando_while 
                 | comando_atribuicao | comando_return
    declaracao_variavel ::= tipo IDENTIFIER ASSIGN expressao SEMICOLON
    tipo ::= INT | FLOAT | STRING | BOOL
    comando_if ::= IF LPAREN expressao_logica RPAREN bloco
                 | IF LPAREN expressao_logica RPAREN bloco ELSE bloco
    comando_while ::= WHILE LPAREN expressao_logica RPAREN bloco
    comando_atribuicao ::= IDENTIFIER ASSIGN expressao SEMICOLON
    comando_return ::= RETURN expressao SEMICOLON
    expressao ::= termo ((PLUS | MINUS) termo)*
    termo ::= fator ((MULTIPLY | DIVIDE | MODULO) fator)*
    fator ::= IDENTIFIER | INTEGER_LITERAL | FLOAT_LITERAL 
            | STRING_LITERAL | BOOLEAN_LITERAL | LPAREN expressao RPAREN
    expressao_logica ::= expressao_relacional ((AND | OR) expressao_relacional)*
    expressao_relacional ::= expressao ((EQUAL | NOT_EQUAL | LESS | GREATER 
                            | LESS_EQUAL | GREATER_EQUAL) expressao)*
                           | NOT expressao_relacional | BOOLEAN_LITERAL
    '''
    print(grammar)


if __name__ == "__main__":
    main()
"""
Testes para o Compilador SimpleLang
Disciplina: Autômatos e Compiladores

Este arquivo contém uma suíte de testes para validar o funcionamento
do analisador léxico e sintático da linguagem SimpleLang.
"""

from lexer import Lexer, LexicalError, TokenType
from parser import Parser, SyntaxError
from main import analyze_code


class TestSuite:
    """Classe para executar testes do compilador SimpleLang"""
    
    def __init__(self):
        self.total_tests = 0
        self.passed_tests = 0
        self.failed_tests = 0
    
    def run_test(self, test_name: str, code: str, should_pass: bool, test_type: str = "both"):
        """
        Executa um teste individual
        
        Args:
            test_name: Nome do teste
            code: Código a ser testado
            should_pass: True se o código deve compilar com sucesso
            test_type: "lexer", "parser" ou "both"
        """
        print(f"\n{'='*60}")
        print(f"TESTE: {test_name}")
        print(f"{'='*60}")
        print(f"Código:\n{code}")
        print(f"Resultado esperado: {'SUCESSO' if should_pass else 'FALHA'}")
        print("-"*60)
        
        self.total_tests += 1
        
        try:
            lexer = Lexer()
            tokens = lexer.tokenize(code)
            
            if test_type in ["lexer", "both"]:
                print("✓ Análise léxica: SUCESSO")
                
                if test_type == "lexer":
                    if should_pass:
                        print("✓ TESTE PASSOU")
                        self.passed_tests += 1
                    else:
                        print("✗ TESTE FALHOU (esperava erro léxico)")
                        self.failed_tests += 1
                    return
            
            if test_type in ["parser", "both"]:
                parser = Parser(tokens)
                ast = parser.parse()
                
                if ast:
                    print("✓ Análise sintática: SUCESSO")
                    if should_pass:
                        print("✓ TESTE PASSOU")
                        self.passed_tests += 1
                    else:
                        print("✗ TESTE FALHOU (esperava erro sintático)")
                        self.failed_tests += 1
                else:
                    print("✗ Análise sintática: FALHA")
                    if not should_pass:
                        print("✓ TESTE PASSOU")
                        self.passed_tests += 1
                    else:
                        print("✗ TESTE FALHOU")
                        self.failed_tests += 1
        
        except LexicalError as e:
            print(f"✗ Erro léxico: {e}")
            if not should_pass and test_type in ["lexer", "both"]:
                print("✓ TESTE PASSOU")
                self.passed_tests += 1
            else:
                print("✗ TESTE FALHOU")
                self.failed_tests += 1
        
        except Exception as e:
            print(f"✗ Erro sintático: {e}")
            if not should_pass and test_type in ["parser", "both"]:
                print("✓ TESTE PASSOU")
                self.passed_tests += 1
            else:
                print("✗ TESTE FALHOU")
                self.failed_tests += 1
    
    def print_summary(self):
        """Imprime o resumo dos testes"""
        print(f"\n{'='*60}")
        print("RESUMO DOS TESTES")
        print(f"{'='*60}")
        print(f"Total de testes: {self.total_tests}")
        print(f"Testes aprovados: {self.passed_tests}")
        print(f"Testes falharam: {self.failed_tests}")
        print(f"Taxa de sucesso: {(self.passed_tests/self.total_tests)*100:.1f}%")
        print(f"{'='*60}")


def main():
    """Executa todos os testes"""
    
    suite = TestSuite()
    
    # TESTES DE ANÁLISE LÉXICA
    print("EXECUTANDO TESTES DE ANÁLISE LÉXICA")
    print("="*80)
    
    # Identificadores válidos
    suite.run_test(
        "Identificadores válidos",
        "int variavel_1 = 10; float _pi = 3.14; string nome123 = \"test\";",
        True,
        "lexer"
    )
    
    # Números válidos
    suite.run_test(
        "Números válidos",
        "int x = 42; float y = 3.14159; float z = 0.5;",
        True,
        "lexer"
    )
    
    # Strings válidas
    suite.run_test(
        "Strings válidas",
        'string msg = "Hello World"; string empty = ""; string escape = "Line\\nBreak";',
        True,
        "lexer"
    )
    
    # Operadores válidos
    suite.run_test(
        "Operadores válidos",
        "x = a + b - c * d / e % f; bool result = (x == y) && (a != b) || (c < d);",
        True,
        "lexer"
    )
    
    # Comentários
    suite.run_test(
        "Comentários válidos",
        "int x = 10; // Este é um comentário\n// Outro comentário\nint y = 20;",
        True,
        "lexer"
    )
    
    # Caracter inválido
    suite.run_test(
        "Caracter inválido",
        "int x = 10@;",
        False,
        "lexer"
    )
    
    # String não fechada
    suite.run_test(
        "String não fechada",
        'string msg = "Hello World;',
        False,
        "lexer"
    )
    
    # Testes de Análise Sintática
    print("\n\nEXECUTANDO TESTES DE ANÁLISE SINTÁTICA")
    print("="*80)
    
    # Programa mínimo válido
    suite.run_test(
        "Programa mínimo válido",
        '''
        int main() {
            return 0;
        }
        ''',
        True
    )
    
    # Declarações de variáveis
    suite.run_test(
        "Declarações de variáveis",
        '''
        int main() {
            int x = 10;
            float y = 3.14;
            string nome = "João";
            bool ativo = true;
            return 0;
        }
        ''',
        True
    )
    
    # Estrutura if-else
    suite.run_test(
        "Estrutura if-else completa",
        '''
        int main() {
            int x = 10;
            if (x > 5) {
                x = x + 1;
            } else {
                x = x - 1;
            }
            return x;
        }
        ''',
        True
    )
    
    # Estrutura while
    suite.run_test(
        "Estrutura while",
        '''
        int main() {
            int contador = 10;
            while (contador > 0) {
                contador = contador - 1;
            }
            return contador;
        }
        ''',
        True
    )
    
    # Expressões aritméticas complexas
    suite.run_test(
        "Expressões aritméticas complexas",
        '''
        int main() {
            int resultado = (10 + 5) * 3 - 8 / 2 % 3;
            return resultado;
        }
        ''',
        True
    )
    
    # Expressões lógicas complexas
    suite.run_test(
        "Expressões lógicas complexas",
        '''
        int main() {
            bool resultado = (x > 5) && (y < 10) || !(z == 0);
            return 0;
        }
        ''',
        True
    )
    
    # Estruturas aninhadas
    suite.run_test(
        "Estruturas aninhadas",
        '''
        int main() {
            int x = 10;
            if (x > 0) {
                while (x > 5) {
                    if (x % 2 == 0) {
                        x = x / 2;
                    } else {
                        x = x - 1;
                    }
                }
            }
            return x;
        }
        ''',
        True
    )
    
    # Testes de Erros Sintáticos
    print("\n\nEXECUTANDO TESTES DE ERROS SINTÁTICOS")
    print("="*80)
    
    # Função main ausente
    suite.run_test(
        "Função main ausente",
        '''
        int funcao() {
            return 0;
        }
        ''',
        False
    )
    
    # Parêntese não fechado
    suite.run_test(
        "Parêntese não fechado",
        '''
        int main() {
            if (x > 5 {
                x = x + 1;
            }
            return 0;
        }
        ''',
        False
    )
    
    # Chave não fechada
    suite.run_test(
        "Chave não fechada",
        '''
        int main() {
            int x = 10;
            return 0;
        ''',
        False
    )
    
    # Ponto e vírgula ausente
    suite.run_test(
        "Ponto e vírgula ausente",
        '''
        int main() {
            int x = 10
            return 0;
        }
        ''',
        False
    )
    
    # Tipo de retorno inválido para main
    suite.run_test(
        "Tipo de retorno inválido para main",
        '''
        string main() {
            return "hello";
        }
        ''',
        False
    )
    
    # Expressão inválida
    suite.run_test(
        "Expressão inválida",
        '''
        int main() {
            int x = 10 + + 5;
            return x;
        }
        ''',
        False
    )
    
    # Imprimir resumo final
    suite.print_summary()
    
    # Demonstração adicional com análise detalhada
    print(f"\n{'='*80}")
    print("Demonstração detalhada com análise léxica e sintática")
    print(f"{'='*80}")
    
    complete_example = '''
    int main() {
        // Declaração de variáveis de diferentes tipos
        int idade = 25;
        float altura = 1.75;
        string nome = "Maria Silva";
        bool estudante = true;
        
        // Estrutura condicional
        if (idade >= 18) {
            if (estudante) {
                altura = altura + 0.1;
            } else {
                idade = idade + 1;
            }
        }
        
        // Laço while
        while (idade < 30) {
            idade = idade + 1;
        }
        
        // Operações aritméticas e lógicas
        int resultado = (idade * 2) + (altura * 100) % 10;
        bool maior_idade = (idade >= 18) && (resultado > 0);
        
        return resultado;
    }
    '''
    
    analyze_code(complete_example, show_tokens=True, show_ast=True)


if __name__ == "__main__":
    main()
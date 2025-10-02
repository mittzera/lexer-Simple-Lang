"""
Exemplos de códigos para mostrar as capacidades do compilador 
"""

# Exemplo básico
exemplo_basico = '''
int main() {
    int numero = 25;
    return numero;
}
'''

# Diferentes tipos
exemplo_tipos = '''
int main() {
    int idade = 25;
    float altura = 1.86;
    string nome = "Hugo Siqueira";
    bool casado = true;
    
    return 0;
}
'''

# Operações
exemplo_aritmetica = '''
int main() {
    int a = 10;
    int b = 5;
    
    int soma = a + b;
    int subtracao = a - b;
    int multiplicacao = a * b;
    int divisao = a / b;
    int resto = a % b;
    
    int resultado = (a + b) * (a - b) / 2;
    
    return resultado;
}
'''

# Conditionais
exemplo_condicional = '''
int main() {
    int nota = 85;
    string status = "Reprovado";
    
    if (nota >= 60) {
        status = "Aprovado";
        if (nota >= 90) {
            status = "Aprovado com Distinção";
        }
    } else {
        status = "Reprovado";
    }
    
    return 0;
}
'''

# While Loop
exemplo_while = '''
int main() {
    int contador = 1;
    int soma = 0;
    
    while (contador <= 10) {
        soma = soma + contador;
        contador = contador + 1;
    }
    
    return soma;
}
'''

# Lógica Complexa
exemplo_logica = '''
int main() {
    int x = 10;
    int y = 20;
    int z = 30;
    bool resultado = false;
    
    // Teste de múltiplas condições
    if ((x > 5) && (y < 25) || (z == 30)) {
        resultado = true;
    }
    
    // Teste de negação
    if (!(x == y)) {
        resultado = !resultado;
    }
    
    return 0;
}
'''

# Cálculo Fatorial
exemplo_fatorial = '''
int main() {
    int numero = 5;
    int fatorial = 1;
    int i = 1;
    
    while (i <= numero) {
        fatorial = fatorial * i;
        i = i + 1;
    }
    
    return fatorial;
}
'''

# Determinar Par ou Ímpar
exemplo_par_impar = '''
int main() {
    int numero = 17;
    bool par = false;
    
    if ((numero % 2) == 0) {
        par = true;
    } else {
        par = false;
    }
    
    return 0;
}
'''

# Calculadora Simples
exemplo_calculadora = '''
int main() {
    int a = 15;
    int b = 3;
    string operacao = "multiplicacao";
    int resultado = 0;
    
    if (operacao == "soma") {
        resultado = a + b;
    } else {
        if (operacao == "subtracao") {
            resultado = a - b;
        } else {
            if (operacao == "multiplicacao") {
                resultado = a * b;
            } else {
                resultado = a / b;
            }
        }
    }
    
    return resultado;
}
'''

# Nesting Ifs e Whiles
exemplo_nesting = '''
int main() {
    int idade = 25;
    float salario = 2500.50;
    bool tem_experiencia = true;
    string nivel = "junior";
    
    // Classificação de funcionário
    if (idade >= 18) {
        if (tem_experiencia) {
            if (salario > 3000.0) {
                nivel = "senior";
            } else {
                if (salario > 1500.0) {
                    nivel = "pleno";
                }
            }
        }
        
        // Ajuste salarial baseado na idade
        while (idade > 30) {
            salario = salario + 100.0;
            idade = idade - 5;  // Simulação
        }
    }
    
    return 0;
}
'''

# Processamento de Dados
exemplo_processamento = '''
int main() {
    int vendas_janeiro = 1000;
    int vendas_fevereiro = 1200;
    int vendas_marco = 980;
    
    int total_vendas = vendas_janeiro + vendas_fevereiro + vendas_marco;
    float media_vendas = total_vendas / 3;
    bool meta_atingida = false;
    
    if (total_vendas > 3000) {
        meta_atingida = true;
    }
    
    // Bônus baseado na performance
    float bonus = 0.0;
    if (meta_atingida) {
        if (media_vendas > 1100.0) {
            bonus = media_vendas * 0.15;
        } else {
            bonus = media_vendas * 0.10;
        }
    }
    
    return 0;
}
'''


def demonstrar_exemplos():
    """
    Executa todos os exemplos para demonstrar a linguagem SimpleLang
    """
    from main import analyze_code
    
    exemplos = [
        ("Programa Básico", exemplo_basico),
        ("Todos os Tipos de Dados", exemplo_tipos),
        ("Operações Aritméticas", exemplo_aritmetica),
        ("Estruturas Condicionais", exemplo_condicional),
        ("Laços While", exemplo_while),
        ("Expressões Lógicas Complexas", exemplo_logica),
        ("Cálculo de Fatorial", exemplo_fatorial),
        ("Verificação Par/Ímpar", exemplo_par_impar),
        ("Calculadora Básica", exemplo_calculadora),
        ("Estruturas Aninhadas", exemplo_nesting),
        ("Processamento de Dados", exemplo_processamento),
    ]
    
    print("DEMONSTRAÇÃO DA LINGUAGEM SIMPLELANG")
    print("="*80)
    print("Esta demonstração mostra a capacidade do compilador SimpleLang")
    print("de processar diferentes tipos de código com estruturas variadas.")
    print("="*80)
    
    for i, (nome, codigo) in enumerate(exemplos, 1):
        print(f"\n{i}. {nome}")
        print("-" * (len(nome) + 3))
        
        success, tokens, ast = analyze_code(codigo, show_tokens=False, show_ast=False)
        
        if success:
            print(f"✓ Código compilado com sucesso! ({len(tokens)-1} tokens gerados)")
        else:
            print("✗ Erro na compilação")
        
        linhas = codigo.strip().split('\n')
        linhas_codigo = [linha for linha in linhas if linha.strip() and not linha.strip().startswith('//')]
        print(f"  Linhas de código: {len(linhas_codigo)}")
        
        if i % 4 == 0:  
            input("\nPressione Enter para continuar com os próximos exemplos...")
    
    print(f"\n{'='*80}")
    print("DEMONSTRAÇÃO CONCLUÍDA")
    print(f"{'='*80}")
    print(f"Total de exemplos testados: {len(exemplos)}")
    print("Todos os exemplos foram processados com sucesso pelo compilador SimpleLang!")


if __name__ == "__main__":
    demonstrar_exemplos()
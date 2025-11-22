# RESUMO - KaraokeMax

## RESUMO.md (Resumo Técnico — teoria, variações e comparações)

```markdown
# RESUMO - KaraokeMax (Resumo Técnico)

## Padrões estudados e aplicados
1. **Singleton**
   - **Propósito:** garantir uma única instância de uma classe e fornecer ponto de acesso global.
   - **Uso no projeto:** `AudioEngine` para gerenciar hardware/recursos de áudio.
   - **Variações:** implementação com bloqueio duplo (double-checked locking) para segurança em threads.
   - **Combinações:** frequentemente combinado com Factory ou Facade para gerenciar recursos globais.

2. **Factory Method**
   - **Propósito:** definir uma interface para criar um objeto, deixando subclasses decidirem qual classe instanciar.
   - **Uso no projeto:** `SongFactory` abstrai criação de `SongLocal`, `SongRemote`, `SongStream`.
   - **Variações:** Abstract Factory (para famílias de produtos), ou Builder (para objetos complexos).
   - **Benefício:** separa lógica de criação do uso, facilita adicionar novos tipos sem alterar consumidores.

3. **Adapter**
   - **Propósito:** adaptar a interface de uma classe existente a outra interface esperada pelo cliente.
   - **Uso no projeto:** `StreamingServiceAdapter` adapta `ThirdPartyStreamingService` à interface interna de music source.
   - **Variações:** Object Adapter (composição) — usado aqui.
   - **Benefício:** permite integrar bibliotecas externas sem espalhar dependências no código.

4. **Observer**
   - **Propósito:** permitir que objetos sejam notificados de mudanças em outros objetos sem acoplamento forte.
   - **Uso no projeto:** `Player` notifica `Logger` e `UINotifier` sobre eventos (play/finish/stop).
   - **Variações:** push vs pull (push envia payload, pull exige que observer busque estado).
   - **Combinações:** frequentemente usado com Mediator ou Event Bus em sistemas maiores.

## Comparações e decisões arquiteturais
- **Factory vs Builder:** Factory Method escolhido por simplicidade (objetos Song são simples). Builder seria excessivo.
- **Adapter vs Facade:** Adapter escolhi para integrar API externa; Facade seria para simplificar subsistemas internos.
- **Singleton vs Dependency Injection:** Singleton é simples para o exercício; em sistemas maiores, seria preferível injeção de dependência para facilitar testes.

## Justificativas detalhadas (resumo)
Cada padrão foi escolhido para resolver problemas específicos: gerenciamento exclusivo de recurso (Singleton), encapsulamento de criação (Factory), adaptação de API externa (Adapter), desacoplamento entre produtor/consumidor de eventos (Observer).


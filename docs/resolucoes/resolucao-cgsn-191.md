# Resolução CGSN nº 191/2026 — NFS-e de padrão nacional obrigatória para ME e EPP a partir de 01/11/2026

> Análise didática para estudo e leitura posterior, incluída em 24/12/2026. Sem inventar: texto da norma, interpretação e lacuna vêm separados.

> **Atualização de 30/12/2026:** a Resolução CGSN nº 200/2026, de 28/12/2026 (DOU extra de 29/12/2026), suspendeu de 01/01 a 28/02/2027 os dispositivos das nº 186, 190, 196 e 199 ligados ao IBS/CBS; o DAS de janeiro e fevereiro de 2027 segue a tributação vigente em 31/12/2026. Os registros desta página sobre o DAS do bimestre em aberto valem como histórico até 24/12/2026. Ver a página da nº 200.

## Ficha da resolução

| Campo | Informação |
|---|---|
| Número (com data) | Resolução CGSN nº 191, de 4 de agosto de 2026 |
| Publicação no DOU | 10/08/2026, edição extra nº 149-A, Seção 1 – Extra A, página 8 |
| Ementa (literal) | "Altera a Resolução CGSN nº 140, de 22 de maio de 2018, que dispõe sobre o Regime Especial Unificado de Arrecadação de Tributos e Contribuições devidos pelas Microempresas e Empresas de Pequeno Porte - Simples Nacional." |
| Norma(s) alterada(s)/revogada(s) | Altera a Resolução CGSN nº 140/2018 (arts. 59 e 79); revoga a Resolução CGSN nº 189, de 23 de abril de 2026 |
| Tema | Obrigatoriedade da NFS-e de padrão nacional, emitida pelo Emissor Nacional (web ou API), para ME e EPP optantes do Simples Nacional prestadoras de serviços, com efeitos a partir de 01/11/2026 |

A resolução tem três artigos: o art. 1º altera a Resolução CGSN nº 140/2018; o art. 2º revoga a Resolução CGSN nº 189/2026; o art. 3º disciplina vigência e produção de efeitos em dois tempos (ver seção 4). Foi assinada por Adriana Gomes Rego, Vice-Presidente do CGSN, com fundamento na Lei Complementar nº 123/2006, no Decreto nº 6.038/2007 e no Regimento Interno aprovado pela Resolução CGSN nº 176/2024. Foi publicada no mesmo DOU (edição extra de 10/08/2026) das Resoluções CGSN nº 190, 192 e 193/2026, formando o pacote de adaptação do Simples Nacional à reforma tributária do consumo — mas o objeto específico da nº 191 é só o documento fiscal de serviços.

## 1. Em linguagem simples

Desde **1º de novembro de 2026**, a microempresa (ME) e a empresa de pequeno porte (EPP) optantes do Simples Nacional que prestam serviços sujeitos à Nota Fiscal de Serviços **não emitem mais a nota no sistema da prefeitura**: emitem a NFS-e de **padrão nacional**, pelo **Emissor Nacional da NFS-e**, seja na aplicação web, seja por integração via API com o sistema (ERP) da empresa.

A regra tinha sido anunciada antes, pela Resolução CGSN nº 189/2026, com início previsto para 01/09/2026. A nº 191 **revogou a nº 189 antes que ela entrasse em vigor** e reeditou a disciplina com dois meses a mais de prazo — 01/11/2026 — e um alargamento pontual: quem tem a opção pelo Simples pendente ou em discussão **administrativa ou judicial** também emite pelo Emissor Nacional, na condição de **optante pendente**, desde o início do período abrangido pela opção.

É importante separar dois calendários que costumam ser confundidos:

1. **Troca do emissor** (esta resolução): vale desde 01/11/2026. De 01/11/2026 a 31/12/2026, a empresa emite pelo Emissor Nacional seguindo as regras então vigentes do Simples Nacional, **sem** aplicar regras de IBS e CBS no âmbito do regime.
2. **IBS e CBS no Simples** (Resolução CGSN nº 190/2026 e Ato Conjunto RFB/CGIBS nº 4/2026): efeitos, em regra, a partir de 01/01/2027, quando os novos tributos passam a integrar o regime e, nas hipóteses da regulamentação, devem ser informados/destacados no documento fiscal. Esse marco de janeiro/2027 deve ser **relido** com o Comunicado Conjunto RFB/CGIBS de 23/12/2026, que fixou o início da cobrança de CBS/IBS em **01/03/2027** (ver seção 6). A obrigação de usar o Emissor Nacional, porém, **não** foi adiada por esse comunicado: ela já produz efeitos desde novembro/2026.

A Receita Federal explicou exatamente essa leitura combinada em notícia oficial de 14/08/2026, afirmando que a nº 191 e o Ato Conjunto nº 4/2026 são "normas voltadas a momentos e situações distintas, sem sobreposição de comandos".

## 2. O que determina (detalhado)

### 2.1. Art. 1º — alterações na Resolução CGSN nº 140/2018

#### 2.1.1. Art. 59, § 1º — a obrigação principal

> "Relativamente à prestação de serviços sujeita à Nota Fiscal de Serviços, a Microempresa (ME) ou Empresa de Pequeno Porte (EPP) optante pelo Simples Nacional utilizará, obrigatoriamente, a Nota Fiscal de Serviço eletrônica (NFS-e) de padrão nacional, emitida pelo Emissor Nacional da NFS-e, por meio das seguintes versões: I - emissor de NFS-e web; e II - serviço de comunicação do tipo Interface de Programação de Aplicativos (API)."

- Sujeito: **ME ou EPP optante** pelo Simples Nacional.
- Objeto: **prestação de serviços sujeita à Nota Fiscal de Serviços**. A resolução não lista serviços; a sujeição depende da legislação do ISS.
- Documento e canal: **NFS-e de padrão nacional**, pelo **Emissor Nacional**, em exatamente duas vias — **emissor web** ou **API**. Não há alternativa de emissão pelo sistema municipal para esse público.
- O comando é obrigatório ("utilizará, obrigatoriamente"), não facultativo nem preferencial.

#### 2.1.2. Art. 59, § 1º-A — quem também emite pelo Emissor Nacional

A ME ou EPP emitirá o documento pelo Emissor Nacional **ainda** quando:

- **I** — "a opção pelo Simples Nacional estiver pendente, em discussão administrativa ou judicial, que possa resultar em inclusão retroativa no regime simplificado, ainda que futura e incerta, hipótese em que a emissão pelo Emissor Nacional da NFS-e será realizada como optante pendente a partir do início do período abrangido pela opção"; e
- **II** — "estiver sob efeitos do impedimento de que trata o art. 12 desta Resolução" (impedimento de recolher ICMS/ISS — e IBS, na redação dada pela nº 190/2026 — pelo Simples Nacional por ultrapassagem do sublimite de receita bruta).

Duas observações de estudo:

- O inciso I é **mais largo** que o texto revogado da nº 189/2026, que falava só em discussão administrativa. A nº 191 incluiu a discussão **judicial** e criou a regra operacional da emissão **como optante pendente desde o início do período da opção**. Na prática, discutir a opção — na via administrativa ou na Justiça — não é motivo para ficar fora do Emissor Nacional.
- O inciso II impede a leitura de que a EPP impedida pelo sublimite voltaria ao emissor municipal: mesmo impedida de recolher os tributos sobre consumo no DAS, ela continua emitindo a NFS-e pelo Emissor Nacional.

#### 2.1.3. Art. 59, § 1º-B — vedação para operação sujeita apenas ao ICMS

> "É vedada a emissão, pela ME ou EPP, da NFS-e de que tratam os §§ 1º e 1º-A em operações sujeitas apenas à incidência do ICMS."

A NFS-e nacional é documento de serviço. Operação sujeita exclusivamente ao ICMS (venda de mercadorias, por exemplo) exige o documento fiscal próprio (NF-e/NFC-e, conforme o caso) e **não** pode ser acobertada pela NFS-e de padrão nacional. A vedação alcança também as hipóteses do § 1º-A.

#### 2.1.4. Art. 59, § 1º-C — validade nacional e constituição do crédito

A NFS-e dos §§ 1º e 1º-A **possui validade em todo o território nacional** e é **elemento suficiente para a fundamentação e a constituição do crédito tributário**. O documento não depende de reconhecimento pelo município do prestador ou do tomador para valer, e fundamenta/constitui, por si só, o crédito tributário correspondente.

#### 2.1.5. Art. 59, §§ 1º-D e 1º-E — acesso dos entes federados aos dados

O acesso dos entes da Federação aos arquivos de dados da NFS-e de padrão nacional ocorre por meio de:

- **I** — área restrita do **Painel Municipal NFS-e**, no caso dos municípios; e
- **II** — **disponibilização dos documentos fiscais** aos entes da Federação em **ambiente compartilhado de dados**.

O acesso se dá mediante atendimento a **requisitos mínimos de segurança** do ambiente de dados da NFS-e (§ 1º-E). Este bloco se dirige às administrações tributárias: é o canal pelo qual municípios e demais entes enxergam as notas emitidas no ambiente nacional, substituindo o acesso antes feito nos sistemas municipais. Para a empresa emissora, não cria obrigação nova além de emitir pelo Emissor Nacional.

#### 2.1.6. Art. 79, inciso II — certificação digital

Nova redação ao inciso II do art. 79 da Resolução nº 140/2018 (hipóteses de exigência de certificação digital), para prever a **"emissão de documento fiscal eletrônico, quando a obrigatoriedade estiver prevista em norma específica"**. É ajuste de coerência com a obrigatoriedade criada no art. 59.

### 2.2. Art. 2º — revogação da Resolução CGSN nº 189/2026

> "Fica revogada a Resolução CGSN nº 189, de 23 de abril de 2026."

Revogação **expressa e integral**. Como a nº 189 só entraria em vigor em 01/09/2026 e a revogação produziu efeitos imediatos na publicação da nº 191 (10/08/2026), a nº 189 nunca vigorou. A data de 01/09/2026 deixou de ter qualquer validade.

### 2.3. Art. 3º — vigência e produção de efeitos em dois tempos

> "Esta Resolução entra em vigor na data de sua publicação no Diário Oficial da União e produzirá efeitos: I - a partir de 01 de novembro de 2026, em relação ao art. 1º; e II - imediatamente, em relação aos demais artigos."

- **Vigência:** desde a publicação, 10/08/2026.
- **Efeitos do art. 1º** (a nova redação dos arts. 59 e 79 da Resolução nº 140/2018, isto é, a obrigação de emitir pelo Emissor Nacional): a partir de **01/11/2026**.
- **Efeitos dos demais artigos** (incluída a revogação da nº 189): **imediatamente**, ou seja, desde 10/08/2026.

A distinção vigência × efeitos é o ponto técnico central da resolução: entre 10/08/2026 e 31/10/2026, a norma já existia e já tinha revogado a anterior, mas a obrigação de trocar de emissor ainda não produzia efeitos — foi a janela de adaptação.

## 3. Quem é afetado

- **ME e EPP optantes do Simples Nacional prestadoras de serviços** sujeitos à Nota Fiscal de Serviços — núcleo da obrigação, desde 01/11/2026, em qualquer município, tenha ele ou não emissor próprio.
- **ME e EPP com opção pelo Simples pendente ou em discussão administrativa ou judicial** com possibilidade de inclusão retroativa — emitem como optante pendente, desde o início do período da opção.
- **EPP sob os efeitos do impedimento do art. 12** da Resolução nº 140/2018 (sublimite ultrapassado).
- **Municípios e demais entes federados** — quanto ao acesso aos dados (Painel Municipal NFS-e e ambiente compartilhado).
- **Fornecedores de ERP/sistemas de faturamento** — indiretamente, pela integração via API ao Emissor Nacional.

Não são destinatários diretos: o **MEI** (já emitia pelo Emissor Nacional por regra anterior, art. 106-A da Resolução nº 140/2018, ajustado depois pela nº 190/2026), empresas **não optantes** e operações **sujeitas apenas ao ICMS** (vedadas para a NFS-e nacional).

## 4. Vigência e prazos

| Marco | Data | Fundamento |
|---|---|---|
| Data da resolução | 04/08/2026 | Cabeçalho da Resolução CGSN nº 191/2026 |
| Publicação no DOU e entrada em vigor | 10/08/2026 (edição extra 149-A, Seção 1 – Extra A, p. 8) | Art. 3º, caput |
| Efeitos imediatos: revogação da nº 189/2026 | 10/08/2026 | Art. 2º c/c art. 3º, II |
| Efeitos do art. 1º: obrigação de emitir pelo Emissor Nacional | 01/11/2026 | Art. 3º, I |
| Período de emissão nacional ainda sem regras de IBS/CBS no Simples | 01/11/2026 a 31/12/2026 | Notícia oficial da Receita Federal de 14/08/2026 (leitura conjunta com o Ato Conjunto RFB/CGIBS nº 4/2026) |
| Início previsto das regras de IBS/CBS para optantes | 01/01/2027 (reler com o marco de cobrança de 01/03/2027) | Resolução CGSN nº 190/2026; Comunicado Conjunto RFB/CGIBS de 23/12/2026 |

A resolução não fixa prazo de testes, escalonamento por porte/atividade nem sanção própria. Também não traz justificativa expressa para o adiamento de 01/09 para 01/11/2026 em relação à nº 189 — o motivo não está no texto da norma (lacuna registrada; explicações sobre "mais tempo de adaptação" são interpretação de comentaristas).

## 5. O que NÃO muda / limites

- **Não altera alíquotas, anexos nem a apuração do Simples Nacional.** É norma de documento fiscal. A incorporação de IBS/CBS ao regime é da Resolução nº 190/2026.
- **Não cria, por si só, destaque de IBS/CBS na NFS-e.** Entre 01/11/2026 e 31/12/2026, emite-se pelo Emissor Nacional pelas regras então vigentes do Simples, sem aplicar IBS/CBS no âmbito do regime (notícia oficial da Receita Federal). O destaque, nas hipóteses da regulamentação, pertence à camada do Ato Conjunto RFB/CGIBS nº 4/2026 e da nº 190/2026, com o marco de cobrança relido para 01/03/2027.
- **Não alcança operação sujeita apenas ao ICMS** — veda expressamente esse uso.
- **Não disciplina o MEI**, cuja obrigação de NFS-e nacional é anterior e própria.
- **Não define quais serviços estão sujeitos à Nota Fiscal de Serviços**; pressupõe a legislação do ISS.
- **Não regula o conteúdo técnico do leiaute** da NFS-e (campos, validações, rejeições): isso está nas normas técnicas do ambiente nacional da NFS-e, fora desta resolução.
- **Não revive a data de 01/09/2026** da revogada nº 189: quem ainda planeja por essa data está usando norma que nunca vigorou.

## 6. Relação com outras normas

- **Lei Complementar nº 123/2006** — fundamento de competência do CGSN, citado no preâmbulo com o Decreto nº 6.038/2007 e o Regimento Interno (Resolução CGSN nº 176/2024).
- **Resolução CGSN nº 140/2018** — norma alterada (arts. 59 e 79). A redação vigente do art. 59, §§ 1º a 1º-E, é a dada por esta resolução.
- **Resolução CGSN nº 189/2026** — revogada pelo art. 2º antes de entrar em vigor; a nº 191 é a reedição da mesma disciplina, com nova data e com os acréscimos do § 1º-A, I (discussão judicial; optante pendente).
- **Resolução CGSN nº 190/2026** — mesmo DOU de 10/08/2026; incorpora IBS e CBS ao Simples Nacional (efeitos, em regra, de 01/01/2027) e ajusta, entre outros, o art. 59, § 9º, e as regras do MEI (arts. 106 a 106-B). Não confundir os papéis: emissor da NFS-e de ME/EPP é nº 191; conteúdo tributário IBS/CBS é nº 190.
- **Resolução CGSN nº 192/2026** — mesmo DOU; trata da arrecadação/partilha (altera a Resolução nº 11/2007 e inclui o CGIBS no fluxo). Sem relação direta com a emissão da NFS-e.
- **LC nº 214/2025 e LC nº 227/2026** — não citadas no texto da nº 191. A conexão é de contexto: a NFS-e de padrão nacional é a infraestrutura documental sobre a qual IBS e CBS incidirão nos serviços, mas a nº 191, em si, só fixa emissor e data.
- **Ato Conjunto RFB/CGIBS nº 4/2026** — documentos fiscais com IBS/CBS; leitura complementar oficial: emissor nacional desde 01/11/2026; regras de CBS/IBS para optantes a partir de 01/01/2027.
- **Marco de 01/03/2027 (Comunicado Conjunto RFB/CGIBS de 23/12/2026)** — cobrança de CBS, IBS e Imposto Seletivo só a partir de 01/03/2027, tributos e escriturações atuais até 28/02/2027, destaque de CBS/IBS até essa data apenas em teste e exceção expressa para o Simples puro (não optante pelo regime regular) quanto a modificar procedimentos/destacar CBS/IBS até 28/02/2027. Esse marco **não** adia a obrigação do Emissor Nacional, vigente desde 01/11/2026; ele exige reler os efeitos de 01/01/2027 ligados à cobrança/destaque de CBS/IBS, sem afirmar revogação de dispositivos desta resolução. A composição do DAS de janeiro e fevereiro de 2027 segue em aberto.

## 7. Checklist prático / de estudo

- [ ] Confirmar que toda NFS-e de ME/EPP optante prestadora de serviços está sendo emitida pelo Emissor Nacional (web ou API) desde 01/11/2026 — e não mais pelo sistema municipal.
- [ ] Se a emissão é via ERP, confirmar a integração por API com o ambiente nacional e o tratamento de rejeições/cancelamentos nesse canal.
- [ ] Verificar se há opção pelo Simples pendente ou em discussão administrativa/judicial e, havendo, se a emissão está como optante pendente desde o início do período da opção.
- [ ] Conferir se a EPP sob impedimento do art. 12 (sublimite) continua emitindo pelo Emissor Nacional.
- [ ] Auditar se nenhuma operação sujeita apenas ao ICMS está sendo documentada com NFS-e nacional (vedação do § 1º-B).
- [ ] Separar os calendários: emissor nacional (01/11/2026, já vigente) × IBS/CBS no documento (marco de cobrança em 01/03/2027, com exceção do Simples puro até 28/02/2027).
- [ ] Atualizar materiais internos que ainda citem a Resolução nº 189/2026 ou a data de 01/09/2026.

## 8. Efeito para empresa do Simples Nacional

Para a ME ou EPP optante prestadora de serviços, o efeito é operacional e já consumado: **troca definitiva do emissor** da NFS-e para o Emissor Nacional, com validade nacional do documento. Quem já emitia pelo Emissor Nacional web não precisou adaptar sistema; quem emitia pelo portal da prefeitura ou por ERP integrado ao município precisou migrar para a web nacional ou para a API nacional.

A obrigação **independe** da escolha entre **Simples puro** (IBS/CBS dentro do DAS) e **regime regular de IBS/CBS** (fora do DAS): nos dois casos, o documento de serviço é a NFS-e de padrão nacional. O que muda entre os modelos é o conteúdo tributário informado/destacado e a apuração — matéria da Resolução nº 190/2026 e dos Atos Conjuntos RFB/CGIBS, com o marco de cobrança de 01/03/2027 e a exceção do Simples puro até 28/02/2027.

Para o **MEI/Simei**, a nº 191 nada muda diretamente: a NFS-e nacional do MEI já era obrigatória e gratuita por regra própria (art. 106-A da Resolução nº 140/2018, na redação ajustada pela nº 190/2026, com dispensa de destaque de IBS/CBS).

## 9. Fontes oficiais

- DOU de 10/08/2026, edição extra nº 149-A, Seção 1 – Extra A, página 8 — texto da Resolução CGSN nº 191, de 4 de agosto de 2026 (consulta pela lista de resoluções do CGSN no sistema de normas da Receita Federal): https://normas.receita.fazenda.gov.br/sijut2consulta/consulta.action?facetsExistentes=tipoAtoFacet&orgaosSelecionados=CGSN&tipoConsulta=formulario&tipoAtoFacet=Resolu%C3%A7%C3%A3o&optOrdem=Publicacao_DESC&p=1
- Receita Federal, notícia oficial de 14/08/2026 — "Simples Nacional: NFS-e Nacional será obrigatória para ME e EPP a partir de 1º de novembro de 2026" (revogação da nº 189, nova data e leitura conjunta com o Ato Conjunto RFB/CGIBS nº 4/2026): https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/agosto/simples-nacional-nfs-e-nacional-sera-obrigatoria-para-me-e-epp-a-partir-de-1o-de-novembro-de-2026

Consulta em 24/12/2026.

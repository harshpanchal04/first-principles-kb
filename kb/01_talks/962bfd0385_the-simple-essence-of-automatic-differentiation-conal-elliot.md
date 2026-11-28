# The Simple Essence of Automatic Differentiation - Conal Elliott
**Speaker:** Conal Elliott (introduced by a host heard as "Daan" and later addressed as "Don") | **Duration:** 1:30:45 | **URL:** https://www.youtube.com/watch?v=ne99laPUxN4 | **Captions:** manual-en | **Visual Dependency:** low | **Schema:** B | **System Regime:** Complicated

> **Core Thesis:** A derivative is a linear map, so automatic differentiation reduces to one structure-preserving translation of identity, composition, projections and fork, and forward mode, reverse mode and backpropagation fall out as different representations of that linear map. [03:11]

## Visual Map (Parts -> Connections -> Pattern)
```mermaid
flowchart TD
    A["Derivative is a linear map"] -->|"specified as"| B["Value paired with its derivative"]
    B -->|"five structure equations"| C["Differentiable functions form a Cartesian category"]
    C -->|"parameterized over"| D["Any Cartesian category as linear maps"]
    D -->|"function or matrix choice"| E["Cost depends on representation"]
    E -->|"continuation trick"| F["Left association gives reverse mode"]
    F -->|"dual category"| G["Transposition gives backpropagation"]
    G -->|"same five equations again"| C
```

| Conventional Assumption | First-Principles Reality | Concrete Story / Proof Anchor |
| :--- | :--- | :--- |
| The derivative of a function at a point is a number, a vector, a covector or a matrix. | The derivative is a linear transformation. Numbers and matrices are only representations of it. | The derivative of a squared is not 2a. It is the linear map that sends da to da times 2a, drawn in the talk as a small box with a as input. [41:05] |
| Automatic differentiation is all about the chain rule. | The chain rule covers only sequential composition, and it is not compositional because the derivative of a composition also needs f itself. The fix is to return the value together with the derivative. | The enhanced specification returns f and its derivative together, so the pair for g after f needs only the pairs for f and g. [09:20] |
| Automatic differentiation, symbolic differentiation and numeric approximation are three different methods, and graphs are the natural model. | Automatic differentiation is symbolic differentiation performed by a compiler, and differentiation is about functions, not graphs. | The speaker calls the secant method terrible for performance and accuracy, and says the graphs in the talk only display results. [51:02] |
| Linear maps should be matrices, because everyone uses matrices. | The matrix representation is called a bad idea. Function representation is cheap to build but costly to turn into data. | A domain of a million dimensions needs a million by a million identity matrix, a million one-hot vectors, and quadratic work. [64:12] |
| Forward mode with dual numbers is a clean model. | A function from dual numbers to dual numbers can make the value out depend on the derivative in, which is meaningless. | Forward mode is correct only because people are careful, per the speaker. The pair of a value and a linear map removes the flaw. [82:41] |

## Core Mechanics & Invariants
Central distinction: the abstract linear map versus its concrete representation. The speaker says choosing the representation is where performance lives, and that the abstract view lets the type system reject matrices that do not fit. [07:03]

Axioms: input and output spaces are vector spaces and the limits exist [04:43]. Category laws are associativity of composition and identity on both sides [14:42]. A Cartesian category adds extract left, extract right and fork [15:28].

- **1. Premise (many derivatives, one idea):** Scalar, vector, covector, Jacobian and higher tensors each come with their own chain rule. Evidence: the speaker lists them and calls the result a complicated, incomplete story. Conclusion: restart from one notion, the derivative as a linear transformation, with type from a to b giving a function from a to linear maps from a to b. [03:57]
- **2. Premise (one chain rule):** Scalar product, dot product, outer product and matrix product all implement composition of linear maps. Evidence: the speaker walks through each. Conclusion: the derivative of g after f at a is the derivative of g at f of a composed with the derivative of f at a. [05:31]
- **3. Premise (compositional specification):** The plain chain rule needs f itself. Evidence: the definition on the slide. Conclusion: the specification D hat of f is f paired with its derivative, wrapped in a type D from a to b, and it is not computable for an arbitrary computable function. [17:49]
- **4. Premise (linear functions):** Derivatives are linear approximations, so a linear function is its own perfect approximation. Evidence: the derivative of x with respect to x is not "one" but the linear map that multiplies by one, which is the identity. Conclusion: the derivative of a linear function is that function at every point. [12:24]
- **5. Premise (structure preservation):** D hat must preserve the category and Cartesian structure. Evidence: five equations, two from category and three from Cartesian, for example D hat of identity is identity and D hat of g after f is the composition of the D hats. Conclusion: solving them as an algebra problem gives the implementation. Composition runs f, then g, and composes the derivatives. Fork runs both independently. [19:21]
- **6. Premise (bilinear multiplication):** Multiplication is not linear. Evidence: at a and b its derivative takes delta a and delta b, scales b by delta a and a by delta b, and adds. Conclusion: this is the Leibniz rule, and it is extra knowledge about a primitive that the five equations do not give. [24:46]
- **7. Premise (parameterize the linear maps):** The code for D uses only identity, composition, projections and fork on linear maps. Evidence: the definitions stay unchanged when the linear-map type becomes a parameter. Conclusion: any Cartesian category can play the role of linear maps. Scale and join, with injections, form the co-Cartesian vocabulary and cover multiplication. [57:58]
- **8. Premise (functions as linear maps):** They are easy to build. Evidence: extracting data means sampling on a basis, one pass per basis vector. Conclusion: for a high-dimensional domain with a one-dimensional result, as in gradient descent, this is not viable. [64:59]
- **9. Premise (matrix association):** Matrix multiplication is associative because function composition is, but the cost changes with the association. Evidence: cost depends only on dimensions, and dimensions are types known at compile time. Conclusion: re-association can be done at compile time, with right association giving forward mode and left association giving reverse mode. [71:07]
- **10. Premise (continuations):** A map from a to b can be represented as a way to consume a given a way to consume b. Evidence: the same five equations solved for a continuation category. Conclusion: every composition becomes left associated, started with the identity continuation, which is reverse mode without graphs, mutation or partial derivatives. [75:46]
- **11. Premise (duality):** Linear maps into the scalar field are isomorphic to the finite-dimensional space itself. Evidence: the dual category has identity as identity, flipped composition, extractors and injectors swapped, fork and join swapped, and scale as itself. Conclusion: this is matrix transposition, and the speaker calls it backpropagation with no mutation, variables, graphs or partial derivatives. [79:36]
- **Squaring and sharing:** The three running examples are squaring, magnitude squared and the cosine and sine of a product. They test scalar and non-scalar domains and codomains. Putting value and derivative in one specification lets the compiler share computation between them. [53:19]
- **Origin of the idea:** The speaker came to this view from compiling Haskell to hardware circuits through the typed lambda calculus, then saw that the categorical approach suits automatic differentiation. [89:39]

> **Extractor Note:** The talk uses slides that the transcript does not show. The statement that all three layers (specification, interface, representation) change independently is an inference from the order of the argument. The caption "ND" at the forward mode sentence is most likely "AD". The compiler named "GFC" is most likely GHC, and the "numerical category" at the Leibniz question is how the captions read.

## Failure Modes, Incentives & Boundary Conditions
- **Specification not computable:** Given a mathematical function, its derivative cannot be computed, even for a continuous or differentiable function. Only a representation of a function can be differentiated, so correctness rests on the derived implementation. [47:12]
- **Vocabulary limit:** Both symbolic and automatic differentiation break when an expression uses something outside the vocabulary with known derivatives. [51:48]
- **Sum types are open:** The speaker does not know whether differentiation is even meaningful for disjoint unions, and thinks there is probably a lovely answer. [43:24]
- **Church encoding unknown:** The speaker does not know if differentiability survives Church encoding of products, and does not know whether the whole development is a free theorem. [44:54]
- **Function representation fails at scale:** The cost of converting to data depends on the domain size, but optimization has a large domain and a one-dimensional codomain. [65:45]
- **Efficiency against modularity:** Programmers want clarity and modularity, and these are at odds with efficient association. The speaker wants the compiler, not the programmer, to choose the association. [70:20]
- **Left association not proved best:** The speaker is not sure full left association is always best for a low-dimensional result, though it matches what backpropagation does. [71:53]
- **Sparse matrices waste work:** Internal matrices are often zero or identity, so building them wastes computation. The speaker is not sure how large the win is from bypassing them with continuations. [74:59]
- **Dual numbers type flaw:** Dual-number forward mode permits functions where the value out depends on the derivative in. The speaker calls this a fundamental flaw. [82:41]
- **Calculus rules hide the chain rule:** Rules like the derivative of sine u being cosine u times du each have the chain rule embedded. The categorical approach separates the primitive rule from the chain rule. [85:01]
- **Modularity lost in translation:** In the squaring example, the translation inlined the function. The speaker says there is no deep reason, and a later version would keep square composed with the extractor. [34:05]

> **Extractor Note:** The talk gives no benchmark, timing or measured machine learning workload. Phrases such as "several millions" are reasoning from dimensions. The transcript does not show how the dual form handles a non-scalar final result, because only the scalar-field case is described.

## See the Matrix (3 Questions to Ask in the Wild)
1. Does this codebase store or pass derivatives, Jacobians or other transforms as concrete arrays before any consumer needs the numbers, so that shape mismatches only show up at run time?
2. In this system, is each primitive rule written together with the composition rule, or is the composition rule written once and the primitives written alone?
3. When a long chain of linear operations is composed, who picks the association order, a programmer or a tool that sees only the dimensions, and does the cost scale with the input size or the output size?

<details>
<summary><strong>Timestamped Evidence Ledger (Click to expand)</strong></summary>

| # | Time | Claim | Verbatim Transcript Snippet |
| :--- | :--- | :--- | :--- |
| 1 | [03:11] | The general notion of derivative is a linear transformation, not a number or matrix. | "there's one general beautiful unifying story which is the derivative is a linear transformation" |
| 2 | [09:20] | Returning the original value together with the derivative makes differentiation compositional. | "we get back a function from a that not only compute this derivative but also the original value" |
| 3 | [19:21] | The specification requires D hat to preserve structure, stated as five equations. | "this not computable function D hat preserves the category and Cartesian structure. Here's what I mean. It's just these five equations." |
| 4 | [24:46] | The derivative of multiplication is the Leibniz rule for products. | "this is what's called the Leibniz rule, rule for products differentiation" |
| 5 | [37:57] | Differentiation is about functions, not graphs. | "differentiation has nothing to do with graphs, unlike differentiation by differentiation, differentiation is about functions, there's no graphs there" |
| 6 | [51:02] | Automatic differentiation is presented as symbolic differentiation done by a compiler. | "What I'm really saying is this, automatic differentiation is symbolic differentiation performed by a compiler" |
| 7 | [64:59] | The function representation costs n passes for an n-dimensional domain. | "we could for an n-dimensional domain make n passes, each on a one-hot vector, very expensive" |
| 8 | [71:07] | Right association gives forward mode and left association gives reverse mode. | "you get what's called forward mode ND, you associate on the left what's called reverse mode AD" |
| 9 | [79:36] | In the dual category fork and join swap and scale stays itself, which is transposition. | "fork is join and join is fork, and scale is itself. If you think of these operations" |
| 10 | [82:41] | Dual numbers allow type-correct but meaningless functions in forward mode. | "the value out cannot depend on the derivative in, and yet the types of it can" |

</details>

%siblings
parents(lena, vova, david).
parents(lena, vova, seva).
parents(lena, vova, angelina).

%grandparetns
parents(valera, natasha, vova).
parents(vasiliy, sveta, lena).

%grandgrandparents
parents(labubu, matcha_tea, velera).
parents(keya, diluc, natasha).
parents(skibidi, cameraman, vasiliy).
parents(amongus, imposter, sveta).

%nephews
parents(amongus, imposter, walter_white).
parents(skibidi, cameraman, jessy_pinkman).

parents(walter_white, jessy_pinkman, met).

spouses(labubu, matcha_tea).
spouses(keya, diluc).
spouses(skibidi, cameraman).
spouses(amongus, imposter).

divorced(valera, natasha).
divorced(vasiliy, sveta).

%born

born(david, 2005).
born(seva, 2002).
born(angelina, 2012).

born(vova, 1967).
born(lena, 1969).

born(valera, 1937).
born(natasha, 1937).
born(vasiliy, 1937).
born(sveta, 1937).

born(labubu, 1905).
born(matcha_tea, 1905).
born(keya, 1905).
born(diluc, 1905).
born(skibidi, 1905).
born(cameraman, 1905).
born(amongus, 1905).
born(imposter, 1905).

dead(velera, 2000).
dead(natasha, 2000).
dead(vasiliy, 2000).
dead(sveta, 2000).

dead(labubu, 1969).
dead(matcha_tea, 1969).
dead(keya, 1969).
dead(diluc, 1969).
dead(skibidi, 1969).
dead(cameraman, 1969).
dead(amongus, 1969).
dead(imposter, 1969).

%rules

siblings(X, Y) :-
    parents(Mama, Papa, X),
    parents(Mama, Papa, Y),
    X \= Y.

grandparent(Grandparent, Grandchild) :-
    (parents(Grandparent, _, Parent) ; parents(_, Grandparent, Parent)),
    (parents(Parent, _, Grandchild) ; parents(_, Parent, Grandchild)).

age(Human, Age) :-
    (dead(Human, X) ->
        born(Human, Year), Age is X - Year ; %if
        born(Human, Year), Age is 2025 - Year). %else

ancestor(A, H) :- parents(A, _, H); parents(_, A, H).

ancestor(A, H) :- parents(A, _, P), ancestor(P, H); parents(_, A, P), ancestor(P, H).

descendant(D, H) :- parents(H, _, D); parents(_, H, D).

descendant(D, H) :- parents(H, _, C), descendant(D, C); parents(_, H, C), descendant(D, C).

when_became_parent(Parent, Age) :- ((parents(Parent, _, Child); parents(_, Parent, Child))
                                   -> born(Parent, PBD),
                                   born(Child, CBD), Age is CBD - PBD;
                                   Age is 0).

nephew(A, N) :- parents(X, _, N), siblings(X, A); parents(_, Y, N), siblings(Y, A);
    parents(X, _, N), siblings(X, Z), spouses(Z, A), Z \= A;
    parents(_, Y, N), siblings(Y, Z), spouses(Z, A), Z \= A;
    parents(X, _, N), siblings(X, Z), spouses(A, Z), Z \= A;
    parents(_, Y, N), siblings(Y, Z), spouses(A, Z), Z \= A.

stepsiblings(X, Y) :- parents(M, F, X), parents(M, AF, Y), X \= Y, F \= AF;
    parents(M, F, X), parents(AM, F, Y), X \= Y, M \= AM.

siblings_amount(Person, Am) :- findall(X, siblings(Person, X), Sib_list), length(Sib_list, Am).

children_amount(Person, Am) :- (setof(C, (parents(Person, X, C); parents(X, Person, C)), Children)
                               -> length(Children, Am);
                               Am = 'No children yet').

still_alive(Person) :- not(dead(Person, _)).
married(Person) :- spouses(Person, _); spouses(_, Person).

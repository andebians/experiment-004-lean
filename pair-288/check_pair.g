#############################################################################
##  check_pair.g -- the pair SmallGroup(288,610), SmallGroup(288,621)
##
##  Run from the root of the repository:
##        gap -q -A -b pair-288/check_pair.g
##  The last line is "PAIR RESULT: PASS" or "PAIR RESULT: FAIL".
##
##  STEP 1  The presentations of the paper (B = C_3) have these identifiers.
##  STEP 2  For t = 0..11 the stored bijection f_t satisfies f_t(x^t) = f_t(x)^t
##          for all 288 elements x.  Both exponents are 12, so all integers t
##          are covered: the individual power maps do NOT separate the groups.
##  STEP 3  No single bijection commutes with x -> x^2 and x -> x^3.  This is
##          the invariant of the written proof, computed on all elements:
##          r(w) = #{x : x^2 = w}; w0 is the only element with r(w0) = 84;
##          S = {w : w^3 = w0, r(w) = 12}; compare the values r(w^2), w in S.
##          A bijection commuting with both maps would preserve these values.
##  Everything is computed from GAP's multiplication of the library groups.
#############################################################################
SetPrintFormattingStatus("*stdout*", false);
Print("check_pair.g -- GAP ", GAPInfo.Version, ", SmallGrp ", InstalledPackageVersion("smallgrp"), "\n");

# STEP 1
Pres := function(variant)
  local F, a1, a2, c, k1, k2, t, rels;
  F := FreeGroup("a1", "a2", "c", "k1", "k2", "t");
  a1 := F.1; a2 := F.2; c := F.3; k1 := F.4; k2 := F.5; t := F.6;
  rels := [a1^3, a2^3, Comm(a1, a2), c^4, k1^2, k2^2, t^2, Comm(c, k1), Comm(c, k2), Comm(k1, k2),
           c*a1*c^-1*a1, c*a2*c^-1*a2, Comm(k1, a1), Comm(k1, a2), Comm(k2, a1), Comm(k2, a2),
           Comm(t, a1), t*a2*t^-1*a2, Comm(t, k1)];
  if variant = "G" then Append(rels, [t*c*t^-1*(c*k1)^-1, t*k2*t^-1*(k2*c^2)^-1]);
  else Append(rels, [Comm(t, c), t*k2*t^-1*(k2*k1)^-1]); fi;
  return Image(IsomorphismPermGroup(F / rels));
end;
IDS := [IdGroup(Pres("G")), IdGroup(Pres("H"))];
OK1 := IDS = [[288, 610], [288, 621]];
Print("STEP 1 identifiers of G_B and H_B for B = C_3: ", IDS, ": ", OK1, "\n");

# STEP 2
CertBij := []; CertN := 0; CertG := 0; CertH := 0; CertE := 0;
Read("pair-288/cert_288_610_621.g");
G := SmallGroup(288, 610); H := SmallGroup(288, 621);
eG := AsSSortedList(G); eH := AsSSortedList(H);
OK2 := [CertN, CertG, CertH, CertE] = [288, 610, 621, 12] and Exponent(G) = 12 and Exponent(H) = 12
       and Length(CertBij) = 12;
Commutes := function(f, t)
  return Set(f) = [1 .. 288] and
         ForAll([1 .. 288], k -> eH[f[PositionSet(eG, eG[k]^t)]] = eH[f[k]]^t);
end;
OK2 := OK2 and ForAll([0 .. 11], t -> Commutes(CertBij[t + 1], t));
Print("STEP 2 bijections f_t, t = 0..11, commute with the t-th power map: ", OK2, "\n");

# STEP 3
Obstruction := function(els)
  local r, w0, S;
  r := ListWithIdenticalEntries(Length(els), 0);
  Perform(els, function(x) local p; p := PositionSet(els, x^2); r[p] := r[p] + 1; end);
  w0 := Filtered(els, w -> r[PositionSet(els, w)] = 84);
  if Length(w0) <> 1 then return fail; fi;
  S := Filtered(els, w -> w^3 = w0[1] and r[PositionSet(els, w)] = 12);
  return Collected(List(S, w -> r[PositionSet(els, w^2)]));
end;
OB := [Obstruction(eG), Obstruction(eH)];
OK3 := OB = [[[20, 2]], [[8, 2]]];
Print("STEP 3 values r(w^2) on S, with multiplicities: ", OB[1], " and ", OB[2],
      "; no bijection commutes with squares and cubes: ", OK3, "\n");
if OK1 and OK2 and OK3 then Print("PAIR RESULT: PASS\n"); else Print("PAIR RESULT: FAIL\n"); fi;
QUIT;

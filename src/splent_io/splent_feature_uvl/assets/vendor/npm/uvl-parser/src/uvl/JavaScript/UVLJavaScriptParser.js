// Generated from ../uvl/JavaScript/UVLJavaScriptParser.g4 by ANTLR 4.13.2
// jshint ignore: start
import antlr4 from 'antlr4';
import UVLJavaScriptParserListener from './UVLJavaScriptParserListener.js';
const serializedATN = [4,1,63,433,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,
4,2,5,7,5,2,6,7,6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,
2,13,7,13,2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,
20,7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,2,27,
7,27,2,28,7,28,2,29,7,29,2,30,7,30,2,31,7,31,2,32,7,32,2,33,7,33,2,34,7,
34,2,35,7,35,2,36,7,36,2,37,7,37,1,0,3,0,78,8,0,1,0,3,0,81,8,0,1,0,3,0,84,
8,0,1,0,3,0,87,8,0,1,0,3,0,90,8,0,1,0,3,0,93,8,0,1,0,3,0,96,8,0,1,0,3,0,
99,8,0,1,0,3,0,102,8,0,1,0,1,0,1,1,1,1,1,1,1,1,5,1,110,8,1,10,1,12,1,113,
9,1,1,1,1,1,1,2,1,2,1,2,1,3,1,3,1,3,1,4,1,4,1,4,1,4,5,4,127,8,4,10,4,12,
4,130,9,4,1,4,1,4,1,5,1,5,1,5,3,5,137,8,5,1,5,1,5,1,6,1,6,1,6,1,6,1,6,1,
6,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,3,7,157,8,7,1,8,1,8,1,8,4,8,162,
8,8,11,8,12,8,163,1,8,1,8,1,9,3,9,169,8,9,1,9,1,9,3,9,173,8,9,1,9,3,9,176,
8,9,1,9,1,9,1,9,4,9,181,8,9,11,9,12,9,182,1,9,1,9,3,9,187,8,9,1,10,1,10,
1,10,1,11,1,11,1,11,1,11,5,11,196,8,11,10,11,12,11,199,9,11,3,11,201,8,11,
1,11,1,11,1,12,1,12,3,12,207,8,12,1,13,1,13,3,13,211,8,13,1,14,1,14,1,15,
1,15,1,15,1,15,1,15,1,15,3,15,221,8,15,1,16,1,16,1,16,1,16,5,16,227,8,16,
10,16,12,16,230,9,16,3,16,232,8,16,1,16,1,16,1,17,1,17,1,17,1,17,3,17,240,
8,17,1,18,1,18,1,18,1,18,5,18,246,8,18,10,18,12,18,249,9,18,3,18,251,8,18,
1,18,1,18,1,19,1,19,1,19,1,19,5,19,259,8,19,10,19,12,19,262,9,19,1,19,1,
19,1,20,1,20,1,20,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,3,21,278,
8,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,5,21,292,
8,21,10,21,12,21,295,9,21,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,
22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,
3,22,321,8,22,1,23,1,23,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,5,24,
334,8,24,10,24,12,24,337,9,24,1,25,1,25,1,25,1,25,1,25,1,25,1,25,1,25,1,
25,5,25,348,8,25,10,25,12,25,351,9,25,1,26,1,26,1,26,1,26,1,26,1,26,1,26,
1,26,1,26,3,26,362,8,26,1,27,1,27,1,27,1,27,3,27,368,8,27,1,28,1,28,1,28,
1,28,1,28,3,28,375,8,28,1,28,1,28,1,28,1,29,1,29,1,29,1,29,1,29,3,29,385,
8,29,1,29,1,29,1,29,1,30,1,30,1,30,1,30,1,30,1,31,1,31,1,31,1,31,1,31,1,
31,1,31,1,31,1,31,1,31,3,31,405,8,31,1,32,1,32,1,32,5,32,410,8,32,10,32,
12,32,413,9,32,1,32,1,32,1,33,1,33,1,34,1,34,1,35,1,35,1,35,1,35,3,35,425,
8,35,3,35,427,8,35,1,36,1,36,1,37,1,37,1,37,0,3,42,48,50,38,0,2,4,6,8,10,
12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58,
60,62,64,66,68,70,72,74,0,4,1,0,60,61,1,0,20,23,2,0,21,21,29,30,1,0,31,34,
461,0,77,1,0,0,0,2,105,1,0,0,0,4,116,1,0,0,0,6,119,1,0,0,0,8,122,1,0,0,0,
10,133,1,0,0,0,12,140,1,0,0,0,14,156,1,0,0,0,16,158,1,0,0,0,18,168,1,0,0,
0,20,188,1,0,0,0,22,191,1,0,0,0,24,206,1,0,0,0,26,208,1,0,0,0,28,212,1,0,
0,0,30,220,1,0,0,0,32,222,1,0,0,0,34,239,1,0,0,0,36,241,1,0,0,0,38,254,1,
0,0,0,40,265,1,0,0,0,42,277,1,0,0,0,44,320,1,0,0,0,46,322,1,0,0,0,48,324,
1,0,0,0,50,338,1,0,0,0,52,361,1,0,0,0,54,367,1,0,0,0,56,369,1,0,0,0,58,379,
1,0,0,0,60,389,1,0,0,0,62,404,1,0,0,0,64,411,1,0,0,0,66,416,1,0,0,0,68,418,
1,0,0,0,70,420,1,0,0,0,72,428,1,0,0,0,74,430,1,0,0,0,76,78,3,6,3,0,77,76,
1,0,0,0,77,78,1,0,0,0,78,80,1,0,0,0,79,81,5,9,0,0,80,79,1,0,0,0,80,81,1,
0,0,0,81,83,1,0,0,0,82,84,3,2,1,0,83,82,1,0,0,0,83,84,1,0,0,0,84,86,1,0,
0,0,85,87,5,9,0,0,86,85,1,0,0,0,86,87,1,0,0,0,87,89,1,0,0,0,88,90,3,8,4,
0,89,88,1,0,0,0,89,90,1,0,0,0,90,92,1,0,0,0,91,93,5,9,0,0,92,91,1,0,0,0,
92,93,1,0,0,0,93,95,1,0,0,0,94,96,3,12,6,0,95,94,1,0,0,0,95,96,1,0,0,0,96,
98,1,0,0,0,97,99,5,9,0,0,98,97,1,0,0,0,98,99,1,0,0,0,99,101,1,0,0,0,100,
102,3,38,19,0,101,100,1,0,0,0,101,102,1,0,0,0,102,103,1,0,0,0,103,104,5,
0,0,1,104,1,1,0,0,0,105,106,5,12,0,0,106,107,5,9,0,0,107,111,5,10,0,0,108,
110,3,4,2,0,109,108,1,0,0,0,110,113,1,0,0,0,111,109,1,0,0,0,111,112,1,0,
0,0,112,114,1,0,0,0,113,111,1,0,0,0,114,115,5,11,0,0,115,3,1,0,0,0,116,117,
3,70,35,0,117,118,5,9,0,0,118,5,1,0,0,0,119,120,5,15,0,0,120,121,3,64,32,
0,121,7,1,0,0,0,122,123,5,14,0,0,123,124,5,9,0,0,124,128,5,10,0,0,125,127,
3,10,5,0,126,125,1,0,0,0,127,130,1,0,0,0,128,126,1,0,0,0,128,129,1,0,0,0,
129,131,1,0,0,0,130,128,1,0,0,0,131,132,5,11,0,0,132,9,1,0,0,0,133,136,3,
64,32,0,134,135,5,16,0,0,135,137,3,64,32,0,136,134,1,0,0,0,136,137,1,0,0,
0,137,138,1,0,0,0,138,139,5,9,0,0,139,11,1,0,0,0,140,141,5,13,0,0,141,142,
5,9,0,0,142,143,5,10,0,0,143,144,3,18,9,0,144,145,5,11,0,0,145,13,1,0,0,
0,146,147,5,35,0,0,147,157,3,16,8,0,148,149,5,36,0,0,149,157,3,16,8,0,150,
151,5,37,0,0,151,157,3,16,8,0,152,153,5,38,0,0,153,157,3,16,8,0,154,155,
5,39,0,0,155,157,3,16,8,0,156,146,1,0,0,0,156,148,1,0,0,0,156,150,1,0,0,
0,156,152,1,0,0,0,156,154,1,0,0,0,157,15,1,0,0,0,158,159,5,9,0,0,159,161,
5,10,0,0,160,162,3,18,9,0,161,160,1,0,0,0,162,163,1,0,0,0,163,161,1,0,0,
0,163,164,1,0,0,0,164,165,1,0,0,0,165,166,5,11,0,0,166,17,1,0,0,0,167,169,
3,68,34,0,168,167,1,0,0,0,168,169,1,0,0,0,169,170,1,0,0,0,170,172,3,64,32,
0,171,173,3,20,10,0,172,171,1,0,0,0,172,173,1,0,0,0,173,175,1,0,0,0,174,
176,3,22,11,0,175,174,1,0,0,0,175,176,1,0,0,0,176,177,1,0,0,0,177,186,5,
9,0,0,178,180,5,10,0,0,179,181,3,14,7,0,180,179,1,0,0,0,181,182,1,0,0,0,
182,180,1,0,0,0,182,183,1,0,0,0,183,184,1,0,0,0,184,185,5,11,0,0,185,187,
1,0,0,0,186,178,1,0,0,0,186,187,1,0,0,0,187,19,1,0,0,0,188,189,5,19,0,0,
189,190,5,39,0,0,190,21,1,0,0,0,191,200,5,5,0,0,192,197,3,24,12,0,193,194,
5,58,0,0,194,196,3,24,12,0,195,193,1,0,0,0,196,199,1,0,0,0,197,195,1,0,0,
0,197,198,1,0,0,0,198,201,1,0,0,0,199,197,1,0,0,0,200,192,1,0,0,0,200,201,
1,0,0,0,201,202,1,0,0,0,202,203,5,6,0,0,203,23,1,0,0,0,204,207,3,26,13,0,
205,207,3,34,17,0,206,204,1,0,0,0,206,205,1,0,0,0,207,25,1,0,0,0,208,210,
3,28,14,0,209,211,3,30,15,0,210,209,1,0,0,0,210,211,1,0,0,0,211,27,1,0,0,
0,212,213,3,66,33,0,213,29,1,0,0,0,214,221,5,57,0,0,215,221,5,55,0,0,216,
221,5,56,0,0,217,221,5,62,0,0,218,221,3,22,11,0,219,221,3,32,16,0,220,214,
1,0,0,0,220,215,1,0,0,0,220,216,1,0,0,0,220,217,1,0,0,0,220,218,1,0,0,0,
220,219,1,0,0,0,221,31,1,0,0,0,222,231,5,3,0,0,223,228,3,30,15,0,224,225,
5,58,0,0,225,227,3,30,15,0,226,224,1,0,0,0,227,230,1,0,0,0,228,226,1,0,0,
0,228,229,1,0,0,0,229,232,1,0,0,0,230,228,1,0,0,0,231,223,1,0,0,0,231,232,
1,0,0,0,232,233,1,0,0,0,233,234,5,4,0,0,234,33,1,0,0,0,235,236,5,17,0,0,
236,240,3,42,21,0,237,238,5,18,0,0,238,240,3,36,18,0,239,235,1,0,0,0,239,
237,1,0,0,0,240,35,1,0,0,0,241,250,5,3,0,0,242,247,3,42,21,0,243,244,5,58,
0,0,244,246,3,42,21,0,245,243,1,0,0,0,246,249,1,0,0,0,247,245,1,0,0,0,247,
248,1,0,0,0,248,251,1,0,0,0,249,247,1,0,0,0,250,242,1,0,0,0,250,251,1,0,
0,0,251,252,1,0,0,0,252,253,5,4,0,0,253,37,1,0,0,0,254,255,5,18,0,0,255,
256,5,9,0,0,256,260,5,10,0,0,257,259,3,40,20,0,258,257,1,0,0,0,259,262,1,
0,0,0,260,258,1,0,0,0,260,261,1,0,0,0,261,263,1,0,0,0,262,260,1,0,0,0,263,
264,5,11,0,0,264,39,1,0,0,0,265,266,3,42,21,0,266,267,5,9,0,0,267,41,1,0,
0,0,268,269,6,21,-1,0,269,278,3,44,22,0,270,278,3,64,32,0,271,272,5,1,0,
0,272,273,3,42,21,0,273,274,5,2,0,0,274,278,1,0,0,0,275,276,5,40,0,0,276,
278,3,42,21,5,277,268,1,0,0,0,277,270,1,0,0,0,277,271,1,0,0,0,277,275,1,
0,0,0,278,293,1,0,0,0,279,280,10,4,0,0,280,281,5,41,0,0,281,292,3,42,21,
5,282,283,10,3,0,0,283,284,5,42,0,0,284,292,3,42,21,4,285,286,10,2,0,0,286,
287,5,44,0,0,287,292,3,42,21,3,288,289,10,1,0,0,289,290,5,43,0,0,290,292,
3,42,21,2,291,279,1,0,0,0,291,282,1,0,0,0,291,285,1,0,0,0,291,288,1,0,0,
0,292,295,1,0,0,0,293,291,1,0,0,0,293,294,1,0,0,0,294,43,1,0,0,0,295,293,
1,0,0,0,296,297,3,46,23,0,297,298,5,45,0,0,298,299,3,46,23,0,299,321,1,0,
0,0,300,301,3,46,23,0,301,302,5,46,0,0,302,303,3,46,23,0,303,321,1,0,0,0,
304,305,3,46,23,0,305,306,5,48,0,0,306,307,3,46,23,0,307,321,1,0,0,0,308,
309,3,46,23,0,309,310,5,47,0,0,310,311,3,46,23,0,311,321,1,0,0,0,312,313,
3,46,23,0,313,314,5,49,0,0,314,315,3,46,23,0,315,321,1,0,0,0,316,317,3,46,
23,0,317,318,5,50,0,0,318,319,3,46,23,0,319,321,1,0,0,0,320,296,1,0,0,0,
320,300,1,0,0,0,320,304,1,0,0,0,320,308,1,0,0,0,320,312,1,0,0,0,320,316,
1,0,0,0,321,45,1,0,0,0,322,323,3,48,24,0,323,47,1,0,0,0,324,325,6,24,-1,
0,325,326,3,50,25,0,326,335,1,0,0,0,327,328,10,3,0,0,328,329,5,53,0,0,329,
334,3,50,25,0,330,331,10,2,0,0,331,332,5,54,0,0,332,334,3,50,25,0,333,327,
1,0,0,0,333,330,1,0,0,0,334,337,1,0,0,0,335,333,1,0,0,0,335,336,1,0,0,0,
336,49,1,0,0,0,337,335,1,0,0,0,338,339,6,25,-1,0,339,340,3,52,26,0,340,349,
1,0,0,0,341,342,10,3,0,0,342,343,5,52,0,0,343,348,3,52,26,0,344,345,10,2,
0,0,345,346,5,51,0,0,346,348,3,52,26,0,347,341,1,0,0,0,347,344,1,0,0,0,348,
351,1,0,0,0,349,347,1,0,0,0,349,350,1,0,0,0,350,51,1,0,0,0,351,349,1,0,0,
0,352,362,5,55,0,0,353,362,5,56,0,0,354,362,5,62,0,0,355,362,3,54,27,0,356,
362,3,64,32,0,357,358,5,1,0,0,358,359,3,46,23,0,359,360,5,2,0,0,360,362,
1,0,0,0,361,352,1,0,0,0,361,353,1,0,0,0,361,354,1,0,0,0,361,355,1,0,0,0,
361,356,1,0,0,0,361,357,1,0,0,0,362,53,1,0,0,0,363,368,3,56,28,0,364,368,
3,58,29,0,365,368,3,60,30,0,366,368,3,62,31,0,367,363,1,0,0,0,367,364,1,
0,0,0,367,365,1,0,0,0,367,366,1,0,0,0,368,55,1,0,0,0,369,370,5,25,0,0,370,
374,5,1,0,0,371,372,3,64,32,0,372,373,5,58,0,0,373,375,1,0,0,0,374,371,1,
0,0,0,374,375,1,0,0,0,375,376,1,0,0,0,376,377,3,64,32,0,377,378,5,2,0,0,
378,57,1,0,0,0,379,380,5,26,0,0,380,384,5,1,0,0,381,382,3,64,32,0,382,383,
5,58,0,0,383,385,1,0,0,0,384,381,1,0,0,0,384,385,1,0,0,0,385,386,1,0,0,0,
386,387,3,64,32,0,387,388,5,2,0,0,388,59,1,0,0,0,389,390,5,24,0,0,390,391,
5,1,0,0,391,392,3,64,32,0,392,393,5,2,0,0,393,61,1,0,0,0,394,395,5,27,0,
0,395,396,5,1,0,0,396,397,3,64,32,0,397,398,5,2,0,0,398,405,1,0,0,0,399,
400,5,28,0,0,400,401,5,1,0,0,401,402,3,64,32,0,402,403,5,2,0,0,403,405,1,
0,0,0,404,394,1,0,0,0,404,399,1,0,0,0,405,63,1,0,0,0,406,407,3,66,33,0,407,
408,5,59,0,0,408,410,1,0,0,0,409,406,1,0,0,0,410,413,1,0,0,0,411,409,1,0,
0,0,411,412,1,0,0,0,412,414,1,0,0,0,413,411,1,0,0,0,414,415,3,66,33,0,415,
65,1,0,0,0,416,417,7,0,0,0,417,67,1,0,0,0,418,419,7,1,0,0,419,69,1,0,0,0,
420,426,3,72,36,0,421,424,5,59,0,0,422,425,3,74,37,0,423,425,5,52,0,0,424,
422,1,0,0,0,424,423,1,0,0,0,425,427,1,0,0,0,426,421,1,0,0,0,426,427,1,0,
0,0,427,71,1,0,0,0,428,429,7,2,0,0,429,73,1,0,0,0,430,431,7,3,0,0,431,75,
1,0,0,0,46,77,80,83,86,89,92,95,98,101,111,128,136,156,163,168,172,175,182,
186,197,200,206,210,220,228,231,239,247,250,260,277,291,293,320,333,335,
347,349,361,367,374,384,404,411,424,426];


const atn = new antlr4.atn.ATNDeserializer().deserialize(serializedATN);

const decisionsToDFA = atn.decisionToState.map( (ds, index) => new antlr4.dfa.DFA(ds, index) );

const sharedContextCache = new antlr4.atn.PredictionContextCache();

export default class UVLJavaScriptParser extends antlr4.Parser {

    static grammarFileName = "UVLJavaScriptParser.g4";
    static literalNames = [ null, "'('", "')'", "'['", "']'", "'{'", "'}'", 
                            "'/*'", "'*/'", null, "'<INDENT>'", "'<DEDENT>'", 
                            "'include'", "'features'", "'imports'", "'namespace'", 
                            "'as'", "'constraint'", "'constraints'", "'cardinality'", 
                            "'String'", "'Boolean'", "'Integer'", "'Real'", 
                            "'len'", "'sum'", "'avg'", "'floor'", "'ceil'", 
                            "'Type'", "'Arithmetic'", "'group-cardinality'", 
                            "'feature-cardinality'", "'aggregate-function'", 
                            "'string-constraints'", "'or'", "'alternative'", 
                            "'optional'", "'mandatory'", null, "'!'", "'&'", 
                            "'|'", "'<=>'", "'=>'", "'=='", "'<'", "'<='", 
                            "'>'", "'>='", "'!='", "'/'", "'*'", "'+'", 
                            "'-'", null, null, null, "','", "'.'" ];
    static symbolicNames = [ null, "OPEN_PAREN", "CLOSE_PAREN", "OPEN_BRACK", 
                             "CLOSE_BRACK", "OPEN_BRACE", "CLOSE_BRACE", 
                             "OPEN_COMMENT", "CLOSE_COMMENT", "NEWLINE", 
                             "INDENT", "DEDENT", "INCLUDE_KEY", "FEATURES_KEY", 
                             "IMPORTS_KEY", "NAMESPACE_KEY", "AS_KEY", "CONSTRAINT_KEY", 
                             "CONSTRAINTS_KEY", "CARDINALITY_KEY", "STRING_KEY", 
                             "BOOLEAN_KEY", "INTEGER_KEY", "REAL_KEY", "LEN_KEY", 
                             "SUM_KEY", "AVG_KEY", "FLOOR_KEY", "CEIL_KEY", 
                             "TYPE_KEY", "ARITHMETIC_KEY", "GROUP_CARDINALITY_KEY", 
                             "FEATURE_CARDINALITY_KEY", "AGGREGATE_KEY", 
                             "STRING_CONSTRAINTS_KEY", "ORGROUP", "ALTERNATIVE", 
                             "OPTIONAL", "MANDATORY", "CARDINALITY", "NOT", 
                             "AND", "OR", "EQUIVALENCE", "IMPLICATION", 
                             "EQUAL", "LOWER", "LOWER_EQUALS", "GREATER", 
                             "GREATER_EQUALS", "NOT_EQUALS", "DIV", "MUL", 
                             "ADD", "SUB", "FLOAT", "INTEGER", "BOOLEAN", 
                             "COMMA", "DOT", "ID_NOT_STRICT", "ID_STRICT", 
                             "STRING", "SKIP_" ];
    static ruleNames = [ "featureModel", "includes", "includeLine", "namespace", 
                         "imports", "importLine", "features", "group", "groupSpec", 
                         "feature", "featureCardinality", "attributes", 
                         "attribute", "valueAttribute", "key", "value", 
                         "vector", "constraintAttribute", "constraintList", 
                         "constraints", "constraintLine", "constraint", 
                         "equation", "expression", "additiveExpression", 
                         "multiplicativeExpression", "primaryExpression", 
                         "aggregateFunction", "sumAggregateFunction", "avgAggregateFunction", 
                         "stringAggregateFunction", "numericAggregateFunction", 
                         "reference", "id", "featureType", "languageLevel", 
                         "majorLevel", "minorLevel" ];

    constructor(input) {
        super(input);
        this._interp = new antlr4.atn.ParserATNSimulator(this, atn, decisionsToDFA, sharedContextCache);
        this.ruleNames = UVLJavaScriptParser.ruleNames;
        this.literalNames = UVLJavaScriptParser.literalNames;
        this.symbolicNames = UVLJavaScriptParser.symbolicNames;
    }

    sempred(localctx, ruleIndex, predIndex) {
    	switch(ruleIndex) {
    	case 21:
    	    		return this.constraint_sempred(localctx, predIndex);
    	case 24:
    	    		return this.additiveExpression_sempred(localctx, predIndex);
    	case 25:
    	    		return this.multiplicativeExpression_sempred(localctx, predIndex);
        default:
            throw "No predicate with index:" + ruleIndex;
       }
    }

    constraint_sempred(localctx, predIndex) {
    	switch(predIndex) {
    		case 0:
    			return this.precpred(this._ctx, 4);
    		case 1:
    			return this.precpred(this._ctx, 3);
    		case 2:
    			return this.precpred(this._ctx, 2);
    		case 3:
    			return this.precpred(this._ctx, 1);
    		default:
    			throw "No predicate with index:" + predIndex;
    	}
    };

    additiveExpression_sempred(localctx, predIndex) {
    	switch(predIndex) {
    		case 4:
    			return this.precpred(this._ctx, 3);
    		case 5:
    			return this.precpred(this._ctx, 2);
    		default:
    			throw "No predicate with index:" + predIndex;
    	}
    };

    multiplicativeExpression_sempred(localctx, predIndex) {
    	switch(predIndex) {
    		case 6:
    			return this.precpred(this._ctx, 3);
    		case 7:
    			return this.precpred(this._ctx, 2);
    		default:
    			throw "No predicate with index:" + predIndex;
    	}
    };




	featureModel() {
	    let localctx = new FeatureModelContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 0, UVLJavaScriptParser.RULE_featureModel);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 77;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if(_la===15) {
	            this.state = 76;
	            this.namespace();
	        }

	        this.state = 80;
	        this._errHandler.sync(this);
	        var la_ = this._interp.adaptivePredict(this._input,1,this._ctx);
	        if(la_===1) {
	            this.state = 79;
	            this.match(UVLJavaScriptParser.NEWLINE);

	        }
	        this.state = 83;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if(_la===12) {
	            this.state = 82;
	            this.includes();
	        }

	        this.state = 86;
	        this._errHandler.sync(this);
	        var la_ = this._interp.adaptivePredict(this._input,3,this._ctx);
	        if(la_===1) {
	            this.state = 85;
	            this.match(UVLJavaScriptParser.NEWLINE);

	        }
	        this.state = 89;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if(_la===14) {
	            this.state = 88;
	            this.imports();
	        }

	        this.state = 92;
	        this._errHandler.sync(this);
	        var la_ = this._interp.adaptivePredict(this._input,5,this._ctx);
	        if(la_===1) {
	            this.state = 91;
	            this.match(UVLJavaScriptParser.NEWLINE);

	        }
	        this.state = 95;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if(_la===13) {
	            this.state = 94;
	            this.features();
	        }

	        this.state = 98;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if(_la===9) {
	            this.state = 97;
	            this.match(UVLJavaScriptParser.NEWLINE);
	        }

	        this.state = 101;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if(_la===18) {
	            this.state = 100;
	            this.constraints();
	        }

	        this.state = 103;
	        this.match(UVLJavaScriptParser.EOF);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	includes() {
	    let localctx = new IncludesContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 2, UVLJavaScriptParser.RULE_includes);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 105;
	        this.match(UVLJavaScriptParser.INCLUDE_KEY);
	        this.state = 106;
	        this.match(UVLJavaScriptParser.NEWLINE);
	        this.state = 107;
	        this.match(UVLJavaScriptParser.INDENT);
	        this.state = 111;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        while((((_la) & ~0x1f) === 0 && ((1 << _la) & 1612709888) !== 0)) {
	            this.state = 108;
	            this.includeLine();
	            this.state = 113;
	            this._errHandler.sync(this);
	            _la = this._input.LA(1);
	        }
	        this.state = 114;
	        this.match(UVLJavaScriptParser.DEDENT);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	includeLine() {
	    let localctx = new IncludeLineContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 4, UVLJavaScriptParser.RULE_includeLine);
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 116;
	        this.languageLevel();
	        this.state = 117;
	        this.match(UVLJavaScriptParser.NEWLINE);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	namespace() {
	    let localctx = new NamespaceContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 6, UVLJavaScriptParser.RULE_namespace);
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 119;
	        this.match(UVLJavaScriptParser.NAMESPACE_KEY);
	        this.state = 120;
	        this.reference();
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	imports() {
	    let localctx = new ImportsContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 8, UVLJavaScriptParser.RULE_imports);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 122;
	        this.match(UVLJavaScriptParser.IMPORTS_KEY);
	        this.state = 123;
	        this.match(UVLJavaScriptParser.NEWLINE);
	        this.state = 124;
	        this.match(UVLJavaScriptParser.INDENT);
	        this.state = 128;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        while(_la===60 || _la===61) {
	            this.state = 125;
	            this.importLine();
	            this.state = 130;
	            this._errHandler.sync(this);
	            _la = this._input.LA(1);
	        }
	        this.state = 131;
	        this.match(UVLJavaScriptParser.DEDENT);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	importLine() {
	    let localctx = new ImportLineContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 10, UVLJavaScriptParser.RULE_importLine);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 133;
	        localctx.ns = this.reference();
	        this.state = 136;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if(_la===16) {
	            this.state = 134;
	            this.match(UVLJavaScriptParser.AS_KEY);
	            this.state = 135;
	            localctx.alias = this.reference();
	        }

	        this.state = 138;
	        this.match(UVLJavaScriptParser.NEWLINE);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	features() {
	    let localctx = new FeaturesContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 12, UVLJavaScriptParser.RULE_features);
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 140;
	        this.match(UVLJavaScriptParser.FEATURES_KEY);
	        this.state = 141;
	        this.match(UVLJavaScriptParser.NEWLINE);
	        this.state = 142;
	        this.match(UVLJavaScriptParser.INDENT);
	        this.state = 143;
	        this.feature();
	        this.state = 144;
	        this.match(UVLJavaScriptParser.DEDENT);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	group() {
	    let localctx = new GroupContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 14, UVLJavaScriptParser.RULE_group);
	    try {
	        this.state = 156;
	        this._errHandler.sync(this);
	        switch(this._input.LA(1)) {
	        case 35:
	            localctx = new OrGroupContext(this, localctx);
	            this.enterOuterAlt(localctx, 1);
	            this.state = 146;
	            this.match(UVLJavaScriptParser.ORGROUP);
	            this.state = 147;
	            this.groupSpec();
	            break;
	        case 36:
	            localctx = new AlternativeGroupContext(this, localctx);
	            this.enterOuterAlt(localctx, 2);
	            this.state = 148;
	            this.match(UVLJavaScriptParser.ALTERNATIVE);
	            this.state = 149;
	            this.groupSpec();
	            break;
	        case 37:
	            localctx = new OptionalGroupContext(this, localctx);
	            this.enterOuterAlt(localctx, 3);
	            this.state = 150;
	            this.match(UVLJavaScriptParser.OPTIONAL);
	            this.state = 151;
	            this.groupSpec();
	            break;
	        case 38:
	            localctx = new MandatoryGroupContext(this, localctx);
	            this.enterOuterAlt(localctx, 4);
	            this.state = 152;
	            this.match(UVLJavaScriptParser.MANDATORY);
	            this.state = 153;
	            this.groupSpec();
	            break;
	        case 39:
	            localctx = new CardinalityGroupContext(this, localctx);
	            this.enterOuterAlt(localctx, 5);
	            this.state = 154;
	            this.match(UVLJavaScriptParser.CARDINALITY);
	            this.state = 155;
	            this.groupSpec();
	            break;
	        default:
	            throw new antlr4.error.NoViableAltException(this);
	        }
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	groupSpec() {
	    let localctx = new GroupSpecContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 16, UVLJavaScriptParser.RULE_groupSpec);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 158;
	        this.match(UVLJavaScriptParser.NEWLINE);
	        this.state = 159;
	        this.match(UVLJavaScriptParser.INDENT);
	        this.state = 161; 
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        do {
	            this.state = 160;
	            this.feature();
	            this.state = 163; 
	            this._errHandler.sync(this);
	            _la = this._input.LA(1);
	        } while((((_la) & ~0x1f) === 0 && ((1 << _la) & 15728640) !== 0) || _la===60 || _la===61);
	        this.state = 165;
	        this.match(UVLJavaScriptParser.DEDENT);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	feature() {
	    let localctx = new FeatureContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 18, UVLJavaScriptParser.RULE_feature);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 168;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if((((_la) & ~0x1f) === 0 && ((1 << _la) & 15728640) !== 0)) {
	            this.state = 167;
	            this.featureType();
	        }

	        this.state = 170;
	        this.reference();
	        this.state = 172;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if(_la===19) {
	            this.state = 171;
	            this.featureCardinality();
	        }

	        this.state = 175;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if(_la===5) {
	            this.state = 174;
	            this.attributes();
	        }

	        this.state = 177;
	        this.match(UVLJavaScriptParser.NEWLINE);
	        this.state = 186;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if(_la===10) {
	            this.state = 178;
	            this.match(UVLJavaScriptParser.INDENT);
	            this.state = 180; 
	            this._errHandler.sync(this);
	            _la = this._input.LA(1);
	            do {
	                this.state = 179;
	                this.group();
	                this.state = 182; 
	                this._errHandler.sync(this);
	                _la = this._input.LA(1);
	            } while(((((_la - 35)) & ~0x1f) === 0 && ((1 << (_la - 35)) & 31) !== 0));
	            this.state = 184;
	            this.match(UVLJavaScriptParser.DEDENT);
	        }

	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	featureCardinality() {
	    let localctx = new FeatureCardinalityContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 20, UVLJavaScriptParser.RULE_featureCardinality);
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 188;
	        this.match(UVLJavaScriptParser.CARDINALITY_KEY);
	        this.state = 189;
	        this.match(UVLJavaScriptParser.CARDINALITY);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	attributes() {
	    let localctx = new AttributesContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 22, UVLJavaScriptParser.RULE_attributes);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 191;
	        this.match(UVLJavaScriptParser.OPEN_BRACE);
	        this.state = 200;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if(_la===17 || _la===18 || _la===60 || _la===61) {
	            this.state = 192;
	            this.attribute();
	            this.state = 197;
	            this._errHandler.sync(this);
	            _la = this._input.LA(1);
	            while(_la===58) {
	                this.state = 193;
	                this.match(UVLJavaScriptParser.COMMA);
	                this.state = 194;
	                this.attribute();
	                this.state = 199;
	                this._errHandler.sync(this);
	                _la = this._input.LA(1);
	            }
	        }

	        this.state = 202;
	        this.match(UVLJavaScriptParser.CLOSE_BRACE);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	attribute() {
	    let localctx = new AttributeContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 24, UVLJavaScriptParser.RULE_attribute);
	    try {
	        this.state = 206;
	        this._errHandler.sync(this);
	        switch(this._input.LA(1)) {
	        case 60:
	        case 61:
	            this.enterOuterAlt(localctx, 1);
	            this.state = 204;
	            this.valueAttribute();
	            break;
	        case 17:
	        case 18:
	            this.enterOuterAlt(localctx, 2);
	            this.state = 205;
	            this.constraintAttribute();
	            break;
	        default:
	            throw new antlr4.error.NoViableAltException(this);
	        }
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	valueAttribute() {
	    let localctx = new ValueAttributeContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 26, UVLJavaScriptParser.RULE_valueAttribute);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 208;
	        this.key();
	        this.state = 210;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if(_la===3 || _la===5 || ((((_la - 55)) & ~0x1f) === 0 && ((1 << (_la - 55)) & 135) !== 0)) {
	            this.state = 209;
	            this.value();
	        }

	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	key() {
	    let localctx = new KeyContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 28, UVLJavaScriptParser.RULE_key);
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 212;
	        this.id();
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	value() {
	    let localctx = new ValueContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 30, UVLJavaScriptParser.RULE_value);
	    try {
	        this.state = 220;
	        this._errHandler.sync(this);
	        switch(this._input.LA(1)) {
	        case 57:
	            this.enterOuterAlt(localctx, 1);
	            this.state = 214;
	            this.match(UVLJavaScriptParser.BOOLEAN);
	            break;
	        case 55:
	            this.enterOuterAlt(localctx, 2);
	            this.state = 215;
	            this.match(UVLJavaScriptParser.FLOAT);
	            break;
	        case 56:
	            this.enterOuterAlt(localctx, 3);
	            this.state = 216;
	            this.match(UVLJavaScriptParser.INTEGER);
	            break;
	        case 62:
	            this.enterOuterAlt(localctx, 4);
	            this.state = 217;
	            this.match(UVLJavaScriptParser.STRING);
	            break;
	        case 5:
	            this.enterOuterAlt(localctx, 5);
	            this.state = 218;
	            this.attributes();
	            break;
	        case 3:
	            this.enterOuterAlt(localctx, 6);
	            this.state = 219;
	            this.vector();
	            break;
	        default:
	            throw new antlr4.error.NoViableAltException(this);
	        }
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	vector() {
	    let localctx = new VectorContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 32, UVLJavaScriptParser.RULE_vector);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 222;
	        this.match(UVLJavaScriptParser.OPEN_BRACK);
	        this.state = 231;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if(_la===3 || _la===5 || ((((_la - 55)) & ~0x1f) === 0 && ((1 << (_la - 55)) & 135) !== 0)) {
	            this.state = 223;
	            this.value();
	            this.state = 228;
	            this._errHandler.sync(this);
	            _la = this._input.LA(1);
	            while(_la===58) {
	                this.state = 224;
	                this.match(UVLJavaScriptParser.COMMA);
	                this.state = 225;
	                this.value();
	                this.state = 230;
	                this._errHandler.sync(this);
	                _la = this._input.LA(1);
	            }
	        }

	        this.state = 233;
	        this.match(UVLJavaScriptParser.CLOSE_BRACK);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	constraintAttribute() {
	    let localctx = new ConstraintAttributeContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 34, UVLJavaScriptParser.RULE_constraintAttribute);
	    try {
	        this.state = 239;
	        this._errHandler.sync(this);
	        switch(this._input.LA(1)) {
	        case 17:
	            localctx = new SingleConstraintAttributeContext(this, localctx);
	            this.enterOuterAlt(localctx, 1);
	            this.state = 235;
	            this.match(UVLJavaScriptParser.CONSTRAINT_KEY);
	            this.state = 236;
	            this.constraint(0);
	            break;
	        case 18:
	            localctx = new ListConstraintAttributeContext(this, localctx);
	            this.enterOuterAlt(localctx, 2);
	            this.state = 237;
	            this.match(UVLJavaScriptParser.CONSTRAINTS_KEY);
	            this.state = 238;
	            this.constraintList();
	            break;
	        default:
	            throw new antlr4.error.NoViableAltException(this);
	        }
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	constraintList() {
	    let localctx = new ConstraintListContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 36, UVLJavaScriptParser.RULE_constraintList);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 241;
	        this.match(UVLJavaScriptParser.OPEN_BRACK);
	        this.state = 250;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if((((_la) & ~0x1f) === 0 && ((1 << _la) & 520093698) !== 0) || ((((_la - 40)) & ~0x1f) === 0 && ((1 << (_la - 40)) & 7438337) !== 0)) {
	            this.state = 242;
	            this.constraint(0);
	            this.state = 247;
	            this._errHandler.sync(this);
	            _la = this._input.LA(1);
	            while(_la===58) {
	                this.state = 243;
	                this.match(UVLJavaScriptParser.COMMA);
	                this.state = 244;
	                this.constraint(0);
	                this.state = 249;
	                this._errHandler.sync(this);
	                _la = this._input.LA(1);
	            }
	        }

	        this.state = 252;
	        this.match(UVLJavaScriptParser.CLOSE_BRACK);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	constraints() {
	    let localctx = new ConstraintsContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 38, UVLJavaScriptParser.RULE_constraints);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 254;
	        this.match(UVLJavaScriptParser.CONSTRAINTS_KEY);
	        this.state = 255;
	        this.match(UVLJavaScriptParser.NEWLINE);
	        this.state = 256;
	        this.match(UVLJavaScriptParser.INDENT);
	        this.state = 260;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        while((((_la) & ~0x1f) === 0 && ((1 << _la) & 520093698) !== 0) || ((((_la - 40)) & ~0x1f) === 0 && ((1 << (_la - 40)) & 7438337) !== 0)) {
	            this.state = 257;
	            this.constraintLine();
	            this.state = 262;
	            this._errHandler.sync(this);
	            _la = this._input.LA(1);
	        }
	        this.state = 263;
	        this.match(UVLJavaScriptParser.DEDENT);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	constraintLine() {
	    let localctx = new ConstraintLineContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 40, UVLJavaScriptParser.RULE_constraintLine);
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 265;
	        this.constraint(0);
	        this.state = 266;
	        this.match(UVLJavaScriptParser.NEWLINE);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}


	constraint(_p) {
		if(_p===undefined) {
		    _p = 0;
		}
	    const _parentctx = this._ctx;
	    const _parentState = this.state;
	    let localctx = new ConstraintContext(this, this._ctx, _parentState);
	    let _prevctx = localctx;
	    const _startState = 42;
	    this.enterRecursionRule(localctx, 42, UVLJavaScriptParser.RULE_constraint, _p);
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 277;
	        this._errHandler.sync(this);
	        var la_ = this._interp.adaptivePredict(this._input,30,this._ctx);
	        switch(la_) {
	        case 1:
	            localctx = new EquationConstraintContext(this, localctx);
	            this._ctx = localctx;
	            _prevctx = localctx;

	            this.state = 269;
	            this.equation();
	            break;

	        case 2:
	            localctx = new LiteralConstraintContext(this, localctx);
	            this._ctx = localctx;
	            _prevctx = localctx;
	            this.state = 270;
	            this.reference();
	            break;

	        case 3:
	            localctx = new ParenthesisConstraintContext(this, localctx);
	            this._ctx = localctx;
	            _prevctx = localctx;
	            this.state = 271;
	            this.match(UVLJavaScriptParser.OPEN_PAREN);
	            this.state = 272;
	            this.constraint(0);
	            this.state = 273;
	            this.match(UVLJavaScriptParser.CLOSE_PAREN);
	            break;

	        case 4:
	            localctx = new NotConstraintContext(this, localctx);
	            this._ctx = localctx;
	            _prevctx = localctx;
	            this.state = 275;
	            this.match(UVLJavaScriptParser.NOT);
	            this.state = 276;
	            this.constraint(5);
	            break;

	        }
	        this._ctx.stop = this._input.LT(-1);
	        this.state = 293;
	        this._errHandler.sync(this);
	        var _alt = this._interp.adaptivePredict(this._input,32,this._ctx)
	        while(_alt!=2 && _alt!=antlr4.atn.ATN.INVALID_ALT_NUMBER) {
	            if(_alt===1) {
	                if(this._parseListeners!==null) {
	                    this.triggerExitRuleEvent();
	                }
	                _prevctx = localctx;
	                this.state = 291;
	                this._errHandler.sync(this);
	                var la_ = this._interp.adaptivePredict(this._input,31,this._ctx);
	                switch(la_) {
	                case 1:
	                    localctx = new AndConstraintContext(this, new ConstraintContext(this, _parentctx, _parentState));
	                    this.pushNewRecursionContext(localctx, _startState, UVLJavaScriptParser.RULE_constraint);
	                    this.state = 279;
	                    if (!( this.precpred(this._ctx, 4))) {
	                        throw new antlr4.error.FailedPredicateException(this, "this.precpred(this._ctx, 4)");
	                    }
	                    this.state = 280;
	                    this.match(UVLJavaScriptParser.AND);
	                    this.state = 281;
	                    this.constraint(5);
	                    break;

	                case 2:
	                    localctx = new OrConstraintContext(this, new ConstraintContext(this, _parentctx, _parentState));
	                    this.pushNewRecursionContext(localctx, _startState, UVLJavaScriptParser.RULE_constraint);
	                    this.state = 282;
	                    if (!( this.precpred(this._ctx, 3))) {
	                        throw new antlr4.error.FailedPredicateException(this, "this.precpred(this._ctx, 3)");
	                    }
	                    this.state = 283;
	                    this.match(UVLJavaScriptParser.OR);
	                    this.state = 284;
	                    this.constraint(4);
	                    break;

	                case 3:
	                    localctx = new ImplicationConstraintContext(this, new ConstraintContext(this, _parentctx, _parentState));
	                    this.pushNewRecursionContext(localctx, _startState, UVLJavaScriptParser.RULE_constraint);
	                    this.state = 285;
	                    if (!( this.precpred(this._ctx, 2))) {
	                        throw new antlr4.error.FailedPredicateException(this, "this.precpred(this._ctx, 2)");
	                    }
	                    this.state = 286;
	                    this.match(UVLJavaScriptParser.IMPLICATION);
	                    this.state = 287;
	                    this.constraint(3);
	                    break;

	                case 4:
	                    localctx = new EquivalenceConstraintContext(this, new ConstraintContext(this, _parentctx, _parentState));
	                    this.pushNewRecursionContext(localctx, _startState, UVLJavaScriptParser.RULE_constraint);
	                    this.state = 288;
	                    if (!( this.precpred(this._ctx, 1))) {
	                        throw new antlr4.error.FailedPredicateException(this, "this.precpred(this._ctx, 1)");
	                    }
	                    this.state = 289;
	                    this.match(UVLJavaScriptParser.EQUIVALENCE);
	                    this.state = 290;
	                    this.constraint(2);
	                    break;

	                } 
	            }
	            this.state = 295;
	            this._errHandler.sync(this);
	            _alt = this._interp.adaptivePredict(this._input,32,this._ctx);
	        }

	    } catch( error) {
	        if(error instanceof antlr4.error.RecognitionException) {
		        localctx.exception = error;
		        this._errHandler.reportError(this, error);
		        this._errHandler.recover(this, error);
		    } else {
		    	throw error;
		    }
	    } finally {
	        this.unrollRecursionContexts(_parentctx)
	    }
	    return localctx;
	}



	equation() {
	    let localctx = new EquationContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 44, UVLJavaScriptParser.RULE_equation);
	    try {
	        this.state = 320;
	        this._errHandler.sync(this);
	        var la_ = this._interp.adaptivePredict(this._input,33,this._ctx);
	        switch(la_) {
	        case 1:
	            localctx = new EqualEquationContext(this, localctx);
	            this.enterOuterAlt(localctx, 1);
	            this.state = 296;
	            this.expression();
	            this.state = 297;
	            this.match(UVLJavaScriptParser.EQUAL);
	            this.state = 298;
	            this.expression();
	            break;

	        case 2:
	            localctx = new LowerEquationContext(this, localctx);
	            this.enterOuterAlt(localctx, 2);
	            this.state = 300;
	            this.expression();
	            this.state = 301;
	            this.match(UVLJavaScriptParser.LOWER);
	            this.state = 302;
	            this.expression();
	            break;

	        case 3:
	            localctx = new GreaterEquationContext(this, localctx);
	            this.enterOuterAlt(localctx, 3);
	            this.state = 304;
	            this.expression();
	            this.state = 305;
	            this.match(UVLJavaScriptParser.GREATER);
	            this.state = 306;
	            this.expression();
	            break;

	        case 4:
	            localctx = new LowerEqualsEquationContext(this, localctx);
	            this.enterOuterAlt(localctx, 4);
	            this.state = 308;
	            this.expression();
	            this.state = 309;
	            this.match(UVLJavaScriptParser.LOWER_EQUALS);
	            this.state = 310;
	            this.expression();
	            break;

	        case 5:
	            localctx = new GreaterEqualsEquationContext(this, localctx);
	            this.enterOuterAlt(localctx, 5);
	            this.state = 312;
	            this.expression();
	            this.state = 313;
	            this.match(UVLJavaScriptParser.GREATER_EQUALS);
	            this.state = 314;
	            this.expression();
	            break;

	        case 6:
	            localctx = new NotEqualsEquationContext(this, localctx);
	            this.enterOuterAlt(localctx, 6);
	            this.state = 316;
	            this.expression();
	            this.state = 317;
	            this.match(UVLJavaScriptParser.NOT_EQUALS);
	            this.state = 318;
	            this.expression();
	            break;

	        }
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	expression() {
	    let localctx = new ExpressionContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 46, UVLJavaScriptParser.RULE_expression);
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 322;
	        this.additiveExpression(0);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}


	additiveExpression(_p) {
		if(_p===undefined) {
		    _p = 0;
		}
	    const _parentctx = this._ctx;
	    const _parentState = this.state;
	    let localctx = new AdditiveExpressionContext(this, this._ctx, _parentState);
	    let _prevctx = localctx;
	    const _startState = 48;
	    this.enterRecursionRule(localctx, 48, UVLJavaScriptParser.RULE_additiveExpression, _p);
	    try {
	        this.enterOuterAlt(localctx, 1);
	        localctx = new MultiplicativeExprContext(this, localctx);
	        this._ctx = localctx;
	        _prevctx = localctx;

	        this.state = 325;
	        this.multiplicativeExpression(0);
	        this._ctx.stop = this._input.LT(-1);
	        this.state = 335;
	        this._errHandler.sync(this);
	        var _alt = this._interp.adaptivePredict(this._input,35,this._ctx)
	        while(_alt!=2 && _alt!=antlr4.atn.ATN.INVALID_ALT_NUMBER) {
	            if(_alt===1) {
	                if(this._parseListeners!==null) {
	                    this.triggerExitRuleEvent();
	                }
	                _prevctx = localctx;
	                this.state = 333;
	                this._errHandler.sync(this);
	                var la_ = this._interp.adaptivePredict(this._input,34,this._ctx);
	                switch(la_) {
	                case 1:
	                    localctx = new AddExpressionContext(this, new AdditiveExpressionContext(this, _parentctx, _parentState));
	                    this.pushNewRecursionContext(localctx, _startState, UVLJavaScriptParser.RULE_additiveExpression);
	                    this.state = 327;
	                    if (!( this.precpred(this._ctx, 3))) {
	                        throw new antlr4.error.FailedPredicateException(this, "this.precpred(this._ctx, 3)");
	                    }
	                    this.state = 328;
	                    this.match(UVLJavaScriptParser.ADD);
	                    this.state = 329;
	                    this.multiplicativeExpression(0);
	                    break;

	                case 2:
	                    localctx = new SubExpressionContext(this, new AdditiveExpressionContext(this, _parentctx, _parentState));
	                    this.pushNewRecursionContext(localctx, _startState, UVLJavaScriptParser.RULE_additiveExpression);
	                    this.state = 330;
	                    if (!( this.precpred(this._ctx, 2))) {
	                        throw new antlr4.error.FailedPredicateException(this, "this.precpred(this._ctx, 2)");
	                    }
	                    this.state = 331;
	                    this.match(UVLJavaScriptParser.SUB);
	                    this.state = 332;
	                    this.multiplicativeExpression(0);
	                    break;

	                } 
	            }
	            this.state = 337;
	            this._errHandler.sync(this);
	            _alt = this._interp.adaptivePredict(this._input,35,this._ctx);
	        }

	    } catch( error) {
	        if(error instanceof antlr4.error.RecognitionException) {
		        localctx.exception = error;
		        this._errHandler.reportError(this, error);
		        this._errHandler.recover(this, error);
		    } else {
		    	throw error;
		    }
	    } finally {
	        this.unrollRecursionContexts(_parentctx)
	    }
	    return localctx;
	}


	multiplicativeExpression(_p) {
		if(_p===undefined) {
		    _p = 0;
		}
	    const _parentctx = this._ctx;
	    const _parentState = this.state;
	    let localctx = new MultiplicativeExpressionContext(this, this._ctx, _parentState);
	    let _prevctx = localctx;
	    const _startState = 50;
	    this.enterRecursionRule(localctx, 50, UVLJavaScriptParser.RULE_multiplicativeExpression, _p);
	    try {
	        this.enterOuterAlt(localctx, 1);
	        localctx = new PrimaryExpressionExpressionContext(this, localctx);
	        this._ctx = localctx;
	        _prevctx = localctx;

	        this.state = 339;
	        this.primaryExpression();
	        this._ctx.stop = this._input.LT(-1);
	        this.state = 349;
	        this._errHandler.sync(this);
	        var _alt = this._interp.adaptivePredict(this._input,37,this._ctx)
	        while(_alt!=2 && _alt!=antlr4.atn.ATN.INVALID_ALT_NUMBER) {
	            if(_alt===1) {
	                if(this._parseListeners!==null) {
	                    this.triggerExitRuleEvent();
	                }
	                _prevctx = localctx;
	                this.state = 347;
	                this._errHandler.sync(this);
	                var la_ = this._interp.adaptivePredict(this._input,36,this._ctx);
	                switch(la_) {
	                case 1:
	                    localctx = new MulExpressionContext(this, new MultiplicativeExpressionContext(this, _parentctx, _parentState));
	                    this.pushNewRecursionContext(localctx, _startState, UVLJavaScriptParser.RULE_multiplicativeExpression);
	                    this.state = 341;
	                    if (!( this.precpred(this._ctx, 3))) {
	                        throw new antlr4.error.FailedPredicateException(this, "this.precpred(this._ctx, 3)");
	                    }
	                    this.state = 342;
	                    this.match(UVLJavaScriptParser.MUL);
	                    this.state = 343;
	                    this.primaryExpression();
	                    break;

	                case 2:
	                    localctx = new DivExpressionContext(this, new MultiplicativeExpressionContext(this, _parentctx, _parentState));
	                    this.pushNewRecursionContext(localctx, _startState, UVLJavaScriptParser.RULE_multiplicativeExpression);
	                    this.state = 344;
	                    if (!( this.precpred(this._ctx, 2))) {
	                        throw new antlr4.error.FailedPredicateException(this, "this.precpred(this._ctx, 2)");
	                    }
	                    this.state = 345;
	                    this.match(UVLJavaScriptParser.DIV);
	                    this.state = 346;
	                    this.primaryExpression();
	                    break;

	                } 
	            }
	            this.state = 351;
	            this._errHandler.sync(this);
	            _alt = this._interp.adaptivePredict(this._input,37,this._ctx);
	        }

	    } catch( error) {
	        if(error instanceof antlr4.error.RecognitionException) {
		        localctx.exception = error;
		        this._errHandler.reportError(this, error);
		        this._errHandler.recover(this, error);
		    } else {
		    	throw error;
		    }
	    } finally {
	        this.unrollRecursionContexts(_parentctx)
	    }
	    return localctx;
	}



	primaryExpression() {
	    let localctx = new PrimaryExpressionContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 52, UVLJavaScriptParser.RULE_primaryExpression);
	    try {
	        this.state = 361;
	        this._errHandler.sync(this);
	        switch(this._input.LA(1)) {
	        case 55:
	            localctx = new FloatLiteralExpressionContext(this, localctx);
	            this.enterOuterAlt(localctx, 1);
	            this.state = 352;
	            this.match(UVLJavaScriptParser.FLOAT);
	            break;
	        case 56:
	            localctx = new IntegerLiteralExpressionContext(this, localctx);
	            this.enterOuterAlt(localctx, 2);
	            this.state = 353;
	            this.match(UVLJavaScriptParser.INTEGER);
	            break;
	        case 62:
	            localctx = new StringLiteralExpressionContext(this, localctx);
	            this.enterOuterAlt(localctx, 3);
	            this.state = 354;
	            this.match(UVLJavaScriptParser.STRING);
	            break;
	        case 24:
	        case 25:
	        case 26:
	        case 27:
	        case 28:
	            localctx = new AggregateFunctionExpressionContext(this, localctx);
	            this.enterOuterAlt(localctx, 4);
	            this.state = 355;
	            this.aggregateFunction();
	            break;
	        case 60:
	        case 61:
	            localctx = new LiteralExpressionContext(this, localctx);
	            this.enterOuterAlt(localctx, 5);
	            this.state = 356;
	            this.reference();
	            break;
	        case 1:
	            localctx = new BracketExpressionContext(this, localctx);
	            this.enterOuterAlt(localctx, 6);
	            this.state = 357;
	            this.match(UVLJavaScriptParser.OPEN_PAREN);
	            this.state = 358;
	            this.expression();
	            this.state = 359;
	            this.match(UVLJavaScriptParser.CLOSE_PAREN);
	            break;
	        default:
	            throw new antlr4.error.NoViableAltException(this);
	        }
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	aggregateFunction() {
	    let localctx = new AggregateFunctionContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 54, UVLJavaScriptParser.RULE_aggregateFunction);
	    try {
	        this.state = 367;
	        this._errHandler.sync(this);
	        switch(this._input.LA(1)) {
	        case 25:
	            localctx = new SumAggregateFunctionExpressionContext(this, localctx);
	            this.enterOuterAlt(localctx, 1);
	            this.state = 363;
	            this.sumAggregateFunction();
	            break;
	        case 26:
	            localctx = new AvgAggregateFunctionExpressionContext(this, localctx);
	            this.enterOuterAlt(localctx, 2);
	            this.state = 364;
	            this.avgAggregateFunction();
	            break;
	        case 24:
	            localctx = new StringAggregateFunctionExpressionContext(this, localctx);
	            this.enterOuterAlt(localctx, 3);
	            this.state = 365;
	            this.stringAggregateFunction();
	            break;
	        case 27:
	        case 28:
	            localctx = new NumericAggregateFunctionExpressionContext(this, localctx);
	            this.enterOuterAlt(localctx, 4);
	            this.state = 366;
	            this.numericAggregateFunction();
	            break;
	        default:
	            throw new antlr4.error.NoViableAltException(this);
	        }
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	sumAggregateFunction() {
	    let localctx = new SumAggregateFunctionContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 56, UVLJavaScriptParser.RULE_sumAggregateFunction);
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 369;
	        this.match(UVLJavaScriptParser.SUM_KEY);
	        this.state = 370;
	        this.match(UVLJavaScriptParser.OPEN_PAREN);
	        this.state = 374;
	        this._errHandler.sync(this);
	        var la_ = this._interp.adaptivePredict(this._input,40,this._ctx);
	        if(la_===1) {
	            this.state = 371;
	            this.reference();
	            this.state = 372;
	            this.match(UVLJavaScriptParser.COMMA);

	        }
	        this.state = 376;
	        this.reference();
	        this.state = 377;
	        this.match(UVLJavaScriptParser.CLOSE_PAREN);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	avgAggregateFunction() {
	    let localctx = new AvgAggregateFunctionContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 58, UVLJavaScriptParser.RULE_avgAggregateFunction);
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 379;
	        this.match(UVLJavaScriptParser.AVG_KEY);
	        this.state = 380;
	        this.match(UVLJavaScriptParser.OPEN_PAREN);
	        this.state = 384;
	        this._errHandler.sync(this);
	        var la_ = this._interp.adaptivePredict(this._input,41,this._ctx);
	        if(la_===1) {
	            this.state = 381;
	            this.reference();
	            this.state = 382;
	            this.match(UVLJavaScriptParser.COMMA);

	        }
	        this.state = 386;
	        this.reference();
	        this.state = 387;
	        this.match(UVLJavaScriptParser.CLOSE_PAREN);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	stringAggregateFunction() {
	    let localctx = new StringAggregateFunctionContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 60, UVLJavaScriptParser.RULE_stringAggregateFunction);
	    try {
	        localctx = new LengthAggregateFunctionContext(this, localctx);
	        this.enterOuterAlt(localctx, 1);
	        this.state = 389;
	        this.match(UVLJavaScriptParser.LEN_KEY);
	        this.state = 390;
	        this.match(UVLJavaScriptParser.OPEN_PAREN);
	        this.state = 391;
	        this.reference();
	        this.state = 392;
	        this.match(UVLJavaScriptParser.CLOSE_PAREN);
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	numericAggregateFunction() {
	    let localctx = new NumericAggregateFunctionContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 62, UVLJavaScriptParser.RULE_numericAggregateFunction);
	    try {
	        this.state = 404;
	        this._errHandler.sync(this);
	        switch(this._input.LA(1)) {
	        case 27:
	            localctx = new FloorAggregateFunctionContext(this, localctx);
	            this.enterOuterAlt(localctx, 1);
	            this.state = 394;
	            this.match(UVLJavaScriptParser.FLOOR_KEY);
	            this.state = 395;
	            this.match(UVLJavaScriptParser.OPEN_PAREN);
	            this.state = 396;
	            this.reference();
	            this.state = 397;
	            this.match(UVLJavaScriptParser.CLOSE_PAREN);
	            break;
	        case 28:
	            localctx = new CeilAggregateFunctionContext(this, localctx);
	            this.enterOuterAlt(localctx, 2);
	            this.state = 399;
	            this.match(UVLJavaScriptParser.CEIL_KEY);
	            this.state = 400;
	            this.match(UVLJavaScriptParser.OPEN_PAREN);
	            this.state = 401;
	            this.reference();
	            this.state = 402;
	            this.match(UVLJavaScriptParser.CLOSE_PAREN);
	            break;
	        default:
	            throw new antlr4.error.NoViableAltException(this);
	        }
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	reference() {
	    let localctx = new ReferenceContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 64, UVLJavaScriptParser.RULE_reference);
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 411;
	        this._errHandler.sync(this);
	        var _alt = this._interp.adaptivePredict(this._input,43,this._ctx)
	        while(_alt!=2 && _alt!=antlr4.atn.ATN.INVALID_ALT_NUMBER) {
	            if(_alt===1) {
	                this.state = 406;
	                this.id();
	                this.state = 407;
	                this.match(UVLJavaScriptParser.DOT); 
	            }
	            this.state = 413;
	            this._errHandler.sync(this);
	            _alt = this._interp.adaptivePredict(this._input,43,this._ctx);
	        }

	        this.state = 414;
	        this.id();
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	id() {
	    let localctx = new IdContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 66, UVLJavaScriptParser.RULE_id);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 416;
	        _la = this._input.LA(1);
	        if(!(_la===60 || _la===61)) {
	        this._errHandler.recoverInline(this);
	        }
	        else {
	        	this._errHandler.reportMatch(this);
	            this.consume();
	        }
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	featureType() {
	    let localctx = new FeatureTypeContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 68, UVLJavaScriptParser.RULE_featureType);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 418;
	        _la = this._input.LA(1);
	        if(!((((_la) & ~0x1f) === 0 && ((1 << _la) & 15728640) !== 0))) {
	        this._errHandler.recoverInline(this);
	        }
	        else {
	        	this._errHandler.reportMatch(this);
	            this.consume();
	        }
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	languageLevel() {
	    let localctx = new LanguageLevelContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 70, UVLJavaScriptParser.RULE_languageLevel);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 420;
	        this.majorLevel();
	        this.state = 426;
	        this._errHandler.sync(this);
	        _la = this._input.LA(1);
	        if(_la===59) {
	            this.state = 421;
	            this.match(UVLJavaScriptParser.DOT);
	            this.state = 424;
	            this._errHandler.sync(this);
	            switch(this._input.LA(1)) {
	            case 31:
	            case 32:
	            case 33:
	            case 34:
	                this.state = 422;
	                this.minorLevel();
	                break;
	            case 52:
	                this.state = 423;
	                this.match(UVLJavaScriptParser.MUL);
	                break;
	            default:
	                throw new antlr4.error.NoViableAltException(this);
	            }
	        }

	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	majorLevel() {
	    let localctx = new MajorLevelContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 72, UVLJavaScriptParser.RULE_majorLevel);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 428;
	        _la = this._input.LA(1);
	        if(!((((_la) & ~0x1f) === 0 && ((1 << _la) & 1612709888) !== 0))) {
	        this._errHandler.recoverInline(this);
	        }
	        else {
	        	this._errHandler.reportMatch(this);
	            this.consume();
	        }
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}



	minorLevel() {
	    let localctx = new MinorLevelContext(this, this._ctx, this.state);
	    this.enterRule(localctx, 74, UVLJavaScriptParser.RULE_minorLevel);
	    var _la = 0;
	    try {
	        this.enterOuterAlt(localctx, 1);
	        this.state = 430;
	        _la = this._input.LA(1);
	        if(!(((((_la - 31)) & ~0x1f) === 0 && ((1 << (_la - 31)) & 15) !== 0))) {
	        this._errHandler.recoverInline(this);
	        }
	        else {
	        	this._errHandler.reportMatch(this);
	            this.consume();
	        }
	    } catch (re) {
	    	if(re instanceof antlr4.error.RecognitionException) {
		        localctx.exception = re;
		        this._errHandler.reportError(this, re);
		        this._errHandler.recover(this, re);
		    } else {
		    	throw re;
		    }
	    } finally {
	        this.exitRule();
	    }
	    return localctx;
	}


}

UVLJavaScriptParser.EOF = antlr4.Token.EOF;
UVLJavaScriptParser.OPEN_PAREN = 1;
UVLJavaScriptParser.CLOSE_PAREN = 2;
UVLJavaScriptParser.OPEN_BRACK = 3;
UVLJavaScriptParser.CLOSE_BRACK = 4;
UVLJavaScriptParser.OPEN_BRACE = 5;
UVLJavaScriptParser.CLOSE_BRACE = 6;
UVLJavaScriptParser.OPEN_COMMENT = 7;
UVLJavaScriptParser.CLOSE_COMMENT = 8;
UVLJavaScriptParser.NEWLINE = 9;
UVLJavaScriptParser.INDENT = 10;
UVLJavaScriptParser.DEDENT = 11;
UVLJavaScriptParser.INCLUDE_KEY = 12;
UVLJavaScriptParser.FEATURES_KEY = 13;
UVLJavaScriptParser.IMPORTS_KEY = 14;
UVLJavaScriptParser.NAMESPACE_KEY = 15;
UVLJavaScriptParser.AS_KEY = 16;
UVLJavaScriptParser.CONSTRAINT_KEY = 17;
UVLJavaScriptParser.CONSTRAINTS_KEY = 18;
UVLJavaScriptParser.CARDINALITY_KEY = 19;
UVLJavaScriptParser.STRING_KEY = 20;
UVLJavaScriptParser.BOOLEAN_KEY = 21;
UVLJavaScriptParser.INTEGER_KEY = 22;
UVLJavaScriptParser.REAL_KEY = 23;
UVLJavaScriptParser.LEN_KEY = 24;
UVLJavaScriptParser.SUM_KEY = 25;
UVLJavaScriptParser.AVG_KEY = 26;
UVLJavaScriptParser.FLOOR_KEY = 27;
UVLJavaScriptParser.CEIL_KEY = 28;
UVLJavaScriptParser.TYPE_KEY = 29;
UVLJavaScriptParser.ARITHMETIC_KEY = 30;
UVLJavaScriptParser.GROUP_CARDINALITY_KEY = 31;
UVLJavaScriptParser.FEATURE_CARDINALITY_KEY = 32;
UVLJavaScriptParser.AGGREGATE_KEY = 33;
UVLJavaScriptParser.STRING_CONSTRAINTS_KEY = 34;
UVLJavaScriptParser.ORGROUP = 35;
UVLJavaScriptParser.ALTERNATIVE = 36;
UVLJavaScriptParser.OPTIONAL = 37;
UVLJavaScriptParser.MANDATORY = 38;
UVLJavaScriptParser.CARDINALITY = 39;
UVLJavaScriptParser.NOT = 40;
UVLJavaScriptParser.AND = 41;
UVLJavaScriptParser.OR = 42;
UVLJavaScriptParser.EQUIVALENCE = 43;
UVLJavaScriptParser.IMPLICATION = 44;
UVLJavaScriptParser.EQUAL = 45;
UVLJavaScriptParser.LOWER = 46;
UVLJavaScriptParser.LOWER_EQUALS = 47;
UVLJavaScriptParser.GREATER = 48;
UVLJavaScriptParser.GREATER_EQUALS = 49;
UVLJavaScriptParser.NOT_EQUALS = 50;
UVLJavaScriptParser.DIV = 51;
UVLJavaScriptParser.MUL = 52;
UVLJavaScriptParser.ADD = 53;
UVLJavaScriptParser.SUB = 54;
UVLJavaScriptParser.FLOAT = 55;
UVLJavaScriptParser.INTEGER = 56;
UVLJavaScriptParser.BOOLEAN = 57;
UVLJavaScriptParser.COMMA = 58;
UVLJavaScriptParser.DOT = 59;
UVLJavaScriptParser.ID_NOT_STRICT = 60;
UVLJavaScriptParser.ID_STRICT = 61;
UVLJavaScriptParser.STRING = 62;
UVLJavaScriptParser.SKIP_ = 63;

UVLJavaScriptParser.RULE_featureModel = 0;
UVLJavaScriptParser.RULE_includes = 1;
UVLJavaScriptParser.RULE_includeLine = 2;
UVLJavaScriptParser.RULE_namespace = 3;
UVLJavaScriptParser.RULE_imports = 4;
UVLJavaScriptParser.RULE_importLine = 5;
UVLJavaScriptParser.RULE_features = 6;
UVLJavaScriptParser.RULE_group = 7;
UVLJavaScriptParser.RULE_groupSpec = 8;
UVLJavaScriptParser.RULE_feature = 9;
UVLJavaScriptParser.RULE_featureCardinality = 10;
UVLJavaScriptParser.RULE_attributes = 11;
UVLJavaScriptParser.RULE_attribute = 12;
UVLJavaScriptParser.RULE_valueAttribute = 13;
UVLJavaScriptParser.RULE_key = 14;
UVLJavaScriptParser.RULE_value = 15;
UVLJavaScriptParser.RULE_vector = 16;
UVLJavaScriptParser.RULE_constraintAttribute = 17;
UVLJavaScriptParser.RULE_constraintList = 18;
UVLJavaScriptParser.RULE_constraints = 19;
UVLJavaScriptParser.RULE_constraintLine = 20;
UVLJavaScriptParser.RULE_constraint = 21;
UVLJavaScriptParser.RULE_equation = 22;
UVLJavaScriptParser.RULE_expression = 23;
UVLJavaScriptParser.RULE_additiveExpression = 24;
UVLJavaScriptParser.RULE_multiplicativeExpression = 25;
UVLJavaScriptParser.RULE_primaryExpression = 26;
UVLJavaScriptParser.RULE_aggregateFunction = 27;
UVLJavaScriptParser.RULE_sumAggregateFunction = 28;
UVLJavaScriptParser.RULE_avgAggregateFunction = 29;
UVLJavaScriptParser.RULE_stringAggregateFunction = 30;
UVLJavaScriptParser.RULE_numericAggregateFunction = 31;
UVLJavaScriptParser.RULE_reference = 32;
UVLJavaScriptParser.RULE_id = 33;
UVLJavaScriptParser.RULE_featureType = 34;
UVLJavaScriptParser.RULE_languageLevel = 35;
UVLJavaScriptParser.RULE_majorLevel = 36;
UVLJavaScriptParser.RULE_minorLevel = 37;

class FeatureModelContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_featureModel;
    }

	EOF() {
	    return this.getToken(UVLJavaScriptParser.EOF, 0);
	};

	namespace() {
	    return this.getTypedRuleContext(NamespaceContext,0);
	};

	NEWLINE = function(i) {
		if(i===undefined) {
			i = null;
		}
	    if(i===null) {
	        return this.getTokens(UVLJavaScriptParser.NEWLINE);
	    } else {
	        return this.getToken(UVLJavaScriptParser.NEWLINE, i);
	    }
	};


	includes() {
	    return this.getTypedRuleContext(IncludesContext,0);
	};

	imports() {
	    return this.getTypedRuleContext(ImportsContext,0);
	};

	features() {
	    return this.getTypedRuleContext(FeaturesContext,0);
	};

	constraints() {
	    return this.getTypedRuleContext(ConstraintsContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterFeatureModel(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitFeatureModel(this);
		}
	}


}



class IncludesContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_includes;
    }

	INCLUDE_KEY() {
	    return this.getToken(UVLJavaScriptParser.INCLUDE_KEY, 0);
	};

	NEWLINE() {
	    return this.getToken(UVLJavaScriptParser.NEWLINE, 0);
	};

	INDENT() {
	    return this.getToken(UVLJavaScriptParser.INDENT, 0);
	};

	DEDENT() {
	    return this.getToken(UVLJavaScriptParser.DEDENT, 0);
	};

	includeLine = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(IncludeLineContext);
	    } else {
	        return this.getTypedRuleContext(IncludeLineContext,i);
	    }
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterIncludes(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitIncludes(this);
		}
	}


}



class IncludeLineContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_includeLine;
    }

	languageLevel() {
	    return this.getTypedRuleContext(LanguageLevelContext,0);
	};

	NEWLINE() {
	    return this.getToken(UVLJavaScriptParser.NEWLINE, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterIncludeLine(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitIncludeLine(this);
		}
	}


}



class NamespaceContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_namespace;
    }

	NAMESPACE_KEY() {
	    return this.getToken(UVLJavaScriptParser.NAMESPACE_KEY, 0);
	};

	reference() {
	    return this.getTypedRuleContext(ReferenceContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterNamespace(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitNamespace(this);
		}
	}


}



class ImportsContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_imports;
    }

	IMPORTS_KEY() {
	    return this.getToken(UVLJavaScriptParser.IMPORTS_KEY, 0);
	};

	NEWLINE() {
	    return this.getToken(UVLJavaScriptParser.NEWLINE, 0);
	};

	INDENT() {
	    return this.getToken(UVLJavaScriptParser.INDENT, 0);
	};

	DEDENT() {
	    return this.getToken(UVLJavaScriptParser.DEDENT, 0);
	};

	importLine = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ImportLineContext);
	    } else {
	        return this.getTypedRuleContext(ImportLineContext,i);
	    }
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterImports(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitImports(this);
		}
	}


}



class ImportLineContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_importLine;
        this.ns = null;
        this.alias = null;
    }

	NEWLINE() {
	    return this.getToken(UVLJavaScriptParser.NEWLINE, 0);
	};

	reference = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ReferenceContext);
	    } else {
	        return this.getTypedRuleContext(ReferenceContext,i);
	    }
	};

	AS_KEY() {
	    return this.getToken(UVLJavaScriptParser.AS_KEY, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterImportLine(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitImportLine(this);
		}
	}


}



class FeaturesContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_features;
    }

	FEATURES_KEY() {
	    return this.getToken(UVLJavaScriptParser.FEATURES_KEY, 0);
	};

	NEWLINE() {
	    return this.getToken(UVLJavaScriptParser.NEWLINE, 0);
	};

	INDENT() {
	    return this.getToken(UVLJavaScriptParser.INDENT, 0);
	};

	feature() {
	    return this.getTypedRuleContext(FeatureContext,0);
	};

	DEDENT() {
	    return this.getToken(UVLJavaScriptParser.DEDENT, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterFeatures(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitFeatures(this);
		}
	}


}



class GroupContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_group;
    }


	 
		copyFrom(ctx) {
			super.copyFrom(ctx);
		}

}


class AlternativeGroupContext extends GroupContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	ALTERNATIVE() {
	    return this.getToken(UVLJavaScriptParser.ALTERNATIVE, 0);
	};

	groupSpec() {
	    return this.getTypedRuleContext(GroupSpecContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterAlternativeGroup(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitAlternativeGroup(this);
		}
	}


}

UVLJavaScriptParser.AlternativeGroupContext = AlternativeGroupContext;

class OptionalGroupContext extends GroupContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	OPTIONAL() {
	    return this.getToken(UVLJavaScriptParser.OPTIONAL, 0);
	};

	groupSpec() {
	    return this.getTypedRuleContext(GroupSpecContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterOptionalGroup(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitOptionalGroup(this);
		}
	}


}

UVLJavaScriptParser.OptionalGroupContext = OptionalGroupContext;

class MandatoryGroupContext extends GroupContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	MANDATORY() {
	    return this.getToken(UVLJavaScriptParser.MANDATORY, 0);
	};

	groupSpec() {
	    return this.getTypedRuleContext(GroupSpecContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterMandatoryGroup(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitMandatoryGroup(this);
		}
	}


}

UVLJavaScriptParser.MandatoryGroupContext = MandatoryGroupContext;

class CardinalityGroupContext extends GroupContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	CARDINALITY() {
	    return this.getToken(UVLJavaScriptParser.CARDINALITY, 0);
	};

	groupSpec() {
	    return this.getTypedRuleContext(GroupSpecContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterCardinalityGroup(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitCardinalityGroup(this);
		}
	}


}

UVLJavaScriptParser.CardinalityGroupContext = CardinalityGroupContext;

class OrGroupContext extends GroupContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	ORGROUP() {
	    return this.getToken(UVLJavaScriptParser.ORGROUP, 0);
	};

	groupSpec() {
	    return this.getTypedRuleContext(GroupSpecContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterOrGroup(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitOrGroup(this);
		}
	}


}

UVLJavaScriptParser.OrGroupContext = OrGroupContext;

class GroupSpecContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_groupSpec;
    }

	NEWLINE() {
	    return this.getToken(UVLJavaScriptParser.NEWLINE, 0);
	};

	INDENT() {
	    return this.getToken(UVLJavaScriptParser.INDENT, 0);
	};

	DEDENT() {
	    return this.getToken(UVLJavaScriptParser.DEDENT, 0);
	};

	feature = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(FeatureContext);
	    } else {
	        return this.getTypedRuleContext(FeatureContext,i);
	    }
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterGroupSpec(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitGroupSpec(this);
		}
	}


}



class FeatureContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_feature;
    }

	reference() {
	    return this.getTypedRuleContext(ReferenceContext,0);
	};

	NEWLINE() {
	    return this.getToken(UVLJavaScriptParser.NEWLINE, 0);
	};

	featureType() {
	    return this.getTypedRuleContext(FeatureTypeContext,0);
	};

	featureCardinality() {
	    return this.getTypedRuleContext(FeatureCardinalityContext,0);
	};

	attributes() {
	    return this.getTypedRuleContext(AttributesContext,0);
	};

	INDENT() {
	    return this.getToken(UVLJavaScriptParser.INDENT, 0);
	};

	DEDENT() {
	    return this.getToken(UVLJavaScriptParser.DEDENT, 0);
	};

	group = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(GroupContext);
	    } else {
	        return this.getTypedRuleContext(GroupContext,i);
	    }
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterFeature(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitFeature(this);
		}
	}


}



class FeatureCardinalityContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_featureCardinality;
    }

	CARDINALITY_KEY() {
	    return this.getToken(UVLJavaScriptParser.CARDINALITY_KEY, 0);
	};

	CARDINALITY() {
	    return this.getToken(UVLJavaScriptParser.CARDINALITY, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterFeatureCardinality(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitFeatureCardinality(this);
		}
	}


}



class AttributesContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_attributes;
    }

	OPEN_BRACE() {
	    return this.getToken(UVLJavaScriptParser.OPEN_BRACE, 0);
	};

	CLOSE_BRACE() {
	    return this.getToken(UVLJavaScriptParser.CLOSE_BRACE, 0);
	};

	attribute = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(AttributeContext);
	    } else {
	        return this.getTypedRuleContext(AttributeContext,i);
	    }
	};

	COMMA = function(i) {
		if(i===undefined) {
			i = null;
		}
	    if(i===null) {
	        return this.getTokens(UVLJavaScriptParser.COMMA);
	    } else {
	        return this.getToken(UVLJavaScriptParser.COMMA, i);
	    }
	};


	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterAttributes(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitAttributes(this);
		}
	}


}



class AttributeContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_attribute;
    }

	valueAttribute() {
	    return this.getTypedRuleContext(ValueAttributeContext,0);
	};

	constraintAttribute() {
	    return this.getTypedRuleContext(ConstraintAttributeContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterAttribute(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitAttribute(this);
		}
	}


}



class ValueAttributeContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_valueAttribute;
    }

	key() {
	    return this.getTypedRuleContext(KeyContext,0);
	};

	value() {
	    return this.getTypedRuleContext(ValueContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterValueAttribute(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitValueAttribute(this);
		}
	}


}



class KeyContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_key;
    }

	id() {
	    return this.getTypedRuleContext(IdContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterKey(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitKey(this);
		}
	}


}



class ValueContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_value;
    }

	BOOLEAN() {
	    return this.getToken(UVLJavaScriptParser.BOOLEAN, 0);
	};

	FLOAT() {
	    return this.getToken(UVLJavaScriptParser.FLOAT, 0);
	};

	INTEGER() {
	    return this.getToken(UVLJavaScriptParser.INTEGER, 0);
	};

	STRING() {
	    return this.getToken(UVLJavaScriptParser.STRING, 0);
	};

	attributes() {
	    return this.getTypedRuleContext(AttributesContext,0);
	};

	vector() {
	    return this.getTypedRuleContext(VectorContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterValue(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitValue(this);
		}
	}


}



class VectorContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_vector;
    }

	OPEN_BRACK() {
	    return this.getToken(UVLJavaScriptParser.OPEN_BRACK, 0);
	};

	CLOSE_BRACK() {
	    return this.getToken(UVLJavaScriptParser.CLOSE_BRACK, 0);
	};

	value = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ValueContext);
	    } else {
	        return this.getTypedRuleContext(ValueContext,i);
	    }
	};

	COMMA = function(i) {
		if(i===undefined) {
			i = null;
		}
	    if(i===null) {
	        return this.getTokens(UVLJavaScriptParser.COMMA);
	    } else {
	        return this.getToken(UVLJavaScriptParser.COMMA, i);
	    }
	};


	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterVector(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitVector(this);
		}
	}


}



class ConstraintAttributeContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_constraintAttribute;
    }


	 
		copyFrom(ctx) {
			super.copyFrom(ctx);
		}

}


class ListConstraintAttributeContext extends ConstraintAttributeContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	CONSTRAINTS_KEY() {
	    return this.getToken(UVLJavaScriptParser.CONSTRAINTS_KEY, 0);
	};

	constraintList() {
	    return this.getTypedRuleContext(ConstraintListContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterListConstraintAttribute(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitListConstraintAttribute(this);
		}
	}


}

UVLJavaScriptParser.ListConstraintAttributeContext = ListConstraintAttributeContext;

class SingleConstraintAttributeContext extends ConstraintAttributeContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	CONSTRAINT_KEY() {
	    return this.getToken(UVLJavaScriptParser.CONSTRAINT_KEY, 0);
	};

	constraint() {
	    return this.getTypedRuleContext(ConstraintContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterSingleConstraintAttribute(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitSingleConstraintAttribute(this);
		}
	}


}

UVLJavaScriptParser.SingleConstraintAttributeContext = SingleConstraintAttributeContext;

class ConstraintListContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_constraintList;
    }

	OPEN_BRACK() {
	    return this.getToken(UVLJavaScriptParser.OPEN_BRACK, 0);
	};

	CLOSE_BRACK() {
	    return this.getToken(UVLJavaScriptParser.CLOSE_BRACK, 0);
	};

	constraint = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ConstraintContext);
	    } else {
	        return this.getTypedRuleContext(ConstraintContext,i);
	    }
	};

	COMMA = function(i) {
		if(i===undefined) {
			i = null;
		}
	    if(i===null) {
	        return this.getTokens(UVLJavaScriptParser.COMMA);
	    } else {
	        return this.getToken(UVLJavaScriptParser.COMMA, i);
	    }
	};


	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterConstraintList(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitConstraintList(this);
		}
	}


}



class ConstraintsContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_constraints;
    }

	CONSTRAINTS_KEY() {
	    return this.getToken(UVLJavaScriptParser.CONSTRAINTS_KEY, 0);
	};

	NEWLINE() {
	    return this.getToken(UVLJavaScriptParser.NEWLINE, 0);
	};

	INDENT() {
	    return this.getToken(UVLJavaScriptParser.INDENT, 0);
	};

	DEDENT() {
	    return this.getToken(UVLJavaScriptParser.DEDENT, 0);
	};

	constraintLine = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ConstraintLineContext);
	    } else {
	        return this.getTypedRuleContext(ConstraintLineContext,i);
	    }
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterConstraints(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitConstraints(this);
		}
	}


}



class ConstraintLineContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_constraintLine;
    }

	constraint() {
	    return this.getTypedRuleContext(ConstraintContext,0);
	};

	NEWLINE() {
	    return this.getToken(UVLJavaScriptParser.NEWLINE, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterConstraintLine(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitConstraintLine(this);
		}
	}


}



class ConstraintContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_constraint;
    }


	 
		copyFrom(ctx) {
			super.copyFrom(ctx);
		}

}


class OrConstraintContext extends ConstraintContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	constraint = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ConstraintContext);
	    } else {
	        return this.getTypedRuleContext(ConstraintContext,i);
	    }
	};

	OR() {
	    return this.getToken(UVLJavaScriptParser.OR, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterOrConstraint(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitOrConstraint(this);
		}
	}


}

UVLJavaScriptParser.OrConstraintContext = OrConstraintContext;

class EquationConstraintContext extends ConstraintContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	equation() {
	    return this.getTypedRuleContext(EquationContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterEquationConstraint(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitEquationConstraint(this);
		}
	}


}

UVLJavaScriptParser.EquationConstraintContext = EquationConstraintContext;

class LiteralConstraintContext extends ConstraintContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	reference() {
	    return this.getTypedRuleContext(ReferenceContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterLiteralConstraint(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitLiteralConstraint(this);
		}
	}


}

UVLJavaScriptParser.LiteralConstraintContext = LiteralConstraintContext;

class ParenthesisConstraintContext extends ConstraintContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	OPEN_PAREN() {
	    return this.getToken(UVLJavaScriptParser.OPEN_PAREN, 0);
	};

	constraint() {
	    return this.getTypedRuleContext(ConstraintContext,0);
	};

	CLOSE_PAREN() {
	    return this.getToken(UVLJavaScriptParser.CLOSE_PAREN, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterParenthesisConstraint(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitParenthesisConstraint(this);
		}
	}


}

UVLJavaScriptParser.ParenthesisConstraintContext = ParenthesisConstraintContext;

class NotConstraintContext extends ConstraintContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	NOT() {
	    return this.getToken(UVLJavaScriptParser.NOT, 0);
	};

	constraint() {
	    return this.getTypedRuleContext(ConstraintContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterNotConstraint(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitNotConstraint(this);
		}
	}


}

UVLJavaScriptParser.NotConstraintContext = NotConstraintContext;

class AndConstraintContext extends ConstraintContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	constraint = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ConstraintContext);
	    } else {
	        return this.getTypedRuleContext(ConstraintContext,i);
	    }
	};

	AND() {
	    return this.getToken(UVLJavaScriptParser.AND, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterAndConstraint(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitAndConstraint(this);
		}
	}


}

UVLJavaScriptParser.AndConstraintContext = AndConstraintContext;

class EquivalenceConstraintContext extends ConstraintContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	constraint = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ConstraintContext);
	    } else {
	        return this.getTypedRuleContext(ConstraintContext,i);
	    }
	};

	EQUIVALENCE() {
	    return this.getToken(UVLJavaScriptParser.EQUIVALENCE, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterEquivalenceConstraint(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitEquivalenceConstraint(this);
		}
	}


}

UVLJavaScriptParser.EquivalenceConstraintContext = EquivalenceConstraintContext;

class ImplicationConstraintContext extends ConstraintContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	constraint = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ConstraintContext);
	    } else {
	        return this.getTypedRuleContext(ConstraintContext,i);
	    }
	};

	IMPLICATION() {
	    return this.getToken(UVLJavaScriptParser.IMPLICATION, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterImplicationConstraint(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitImplicationConstraint(this);
		}
	}


}

UVLJavaScriptParser.ImplicationConstraintContext = ImplicationConstraintContext;

class EquationContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_equation;
    }


	 
		copyFrom(ctx) {
			super.copyFrom(ctx);
		}

}


class EqualEquationContext extends EquationContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	expression = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ExpressionContext);
	    } else {
	        return this.getTypedRuleContext(ExpressionContext,i);
	    }
	};

	EQUAL() {
	    return this.getToken(UVLJavaScriptParser.EQUAL, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterEqualEquation(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitEqualEquation(this);
		}
	}


}

UVLJavaScriptParser.EqualEquationContext = EqualEquationContext;

class LowerEquationContext extends EquationContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	expression = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ExpressionContext);
	    } else {
	        return this.getTypedRuleContext(ExpressionContext,i);
	    }
	};

	LOWER() {
	    return this.getToken(UVLJavaScriptParser.LOWER, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterLowerEquation(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitLowerEquation(this);
		}
	}


}

UVLJavaScriptParser.LowerEquationContext = LowerEquationContext;

class LowerEqualsEquationContext extends EquationContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	expression = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ExpressionContext);
	    } else {
	        return this.getTypedRuleContext(ExpressionContext,i);
	    }
	};

	LOWER_EQUALS() {
	    return this.getToken(UVLJavaScriptParser.LOWER_EQUALS, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterLowerEqualsEquation(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitLowerEqualsEquation(this);
		}
	}


}

UVLJavaScriptParser.LowerEqualsEquationContext = LowerEqualsEquationContext;

class GreaterEqualsEquationContext extends EquationContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	expression = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ExpressionContext);
	    } else {
	        return this.getTypedRuleContext(ExpressionContext,i);
	    }
	};

	GREATER_EQUALS() {
	    return this.getToken(UVLJavaScriptParser.GREATER_EQUALS, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterGreaterEqualsEquation(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitGreaterEqualsEquation(this);
		}
	}


}

UVLJavaScriptParser.GreaterEqualsEquationContext = GreaterEqualsEquationContext;

class GreaterEquationContext extends EquationContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	expression = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ExpressionContext);
	    } else {
	        return this.getTypedRuleContext(ExpressionContext,i);
	    }
	};

	GREATER() {
	    return this.getToken(UVLJavaScriptParser.GREATER, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterGreaterEquation(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitGreaterEquation(this);
		}
	}


}

UVLJavaScriptParser.GreaterEquationContext = GreaterEquationContext;

class NotEqualsEquationContext extends EquationContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	expression = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ExpressionContext);
	    } else {
	        return this.getTypedRuleContext(ExpressionContext,i);
	    }
	};

	NOT_EQUALS() {
	    return this.getToken(UVLJavaScriptParser.NOT_EQUALS, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterNotEqualsEquation(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitNotEqualsEquation(this);
		}
	}


}

UVLJavaScriptParser.NotEqualsEquationContext = NotEqualsEquationContext;

class ExpressionContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_expression;
    }

	additiveExpression() {
	    return this.getTypedRuleContext(AdditiveExpressionContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitExpression(this);
		}
	}


}



class AdditiveExpressionContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_additiveExpression;
    }


	 
		copyFrom(ctx) {
			super.copyFrom(ctx);
		}

}


class MultiplicativeExprContext extends AdditiveExpressionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	multiplicativeExpression() {
	    return this.getTypedRuleContext(MultiplicativeExpressionContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterMultiplicativeExpr(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitMultiplicativeExpr(this);
		}
	}


}

UVLJavaScriptParser.MultiplicativeExprContext = MultiplicativeExprContext;

class AddExpressionContext extends AdditiveExpressionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	additiveExpression() {
	    return this.getTypedRuleContext(AdditiveExpressionContext,0);
	};

	ADD() {
	    return this.getToken(UVLJavaScriptParser.ADD, 0);
	};

	multiplicativeExpression() {
	    return this.getTypedRuleContext(MultiplicativeExpressionContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterAddExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitAddExpression(this);
		}
	}


}

UVLJavaScriptParser.AddExpressionContext = AddExpressionContext;

class SubExpressionContext extends AdditiveExpressionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	additiveExpression() {
	    return this.getTypedRuleContext(AdditiveExpressionContext,0);
	};

	SUB() {
	    return this.getToken(UVLJavaScriptParser.SUB, 0);
	};

	multiplicativeExpression() {
	    return this.getTypedRuleContext(MultiplicativeExpressionContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterSubExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitSubExpression(this);
		}
	}


}

UVLJavaScriptParser.SubExpressionContext = SubExpressionContext;

class MultiplicativeExpressionContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_multiplicativeExpression;
    }


	 
		copyFrom(ctx) {
			super.copyFrom(ctx);
		}

}


class PrimaryExpressionExpressionContext extends MultiplicativeExpressionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	primaryExpression() {
	    return this.getTypedRuleContext(PrimaryExpressionContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterPrimaryExpressionExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitPrimaryExpressionExpression(this);
		}
	}


}

UVLJavaScriptParser.PrimaryExpressionExpressionContext = PrimaryExpressionExpressionContext;

class DivExpressionContext extends MultiplicativeExpressionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	multiplicativeExpression() {
	    return this.getTypedRuleContext(MultiplicativeExpressionContext,0);
	};

	DIV() {
	    return this.getToken(UVLJavaScriptParser.DIV, 0);
	};

	primaryExpression() {
	    return this.getTypedRuleContext(PrimaryExpressionContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterDivExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitDivExpression(this);
		}
	}


}

UVLJavaScriptParser.DivExpressionContext = DivExpressionContext;

class MulExpressionContext extends MultiplicativeExpressionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	multiplicativeExpression() {
	    return this.getTypedRuleContext(MultiplicativeExpressionContext,0);
	};

	MUL() {
	    return this.getToken(UVLJavaScriptParser.MUL, 0);
	};

	primaryExpression() {
	    return this.getTypedRuleContext(PrimaryExpressionContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterMulExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitMulExpression(this);
		}
	}


}

UVLJavaScriptParser.MulExpressionContext = MulExpressionContext;

class PrimaryExpressionContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_primaryExpression;
    }


	 
		copyFrom(ctx) {
			super.copyFrom(ctx);
		}

}


class BracketExpressionContext extends PrimaryExpressionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	OPEN_PAREN() {
	    return this.getToken(UVLJavaScriptParser.OPEN_PAREN, 0);
	};

	expression() {
	    return this.getTypedRuleContext(ExpressionContext,0);
	};

	CLOSE_PAREN() {
	    return this.getToken(UVLJavaScriptParser.CLOSE_PAREN, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterBracketExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitBracketExpression(this);
		}
	}


}

UVLJavaScriptParser.BracketExpressionContext = BracketExpressionContext;

class AggregateFunctionExpressionContext extends PrimaryExpressionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	aggregateFunction() {
	    return this.getTypedRuleContext(AggregateFunctionContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterAggregateFunctionExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitAggregateFunctionExpression(this);
		}
	}


}

UVLJavaScriptParser.AggregateFunctionExpressionContext = AggregateFunctionExpressionContext;

class FloatLiteralExpressionContext extends PrimaryExpressionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	FLOAT() {
	    return this.getToken(UVLJavaScriptParser.FLOAT, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterFloatLiteralExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitFloatLiteralExpression(this);
		}
	}


}

UVLJavaScriptParser.FloatLiteralExpressionContext = FloatLiteralExpressionContext;

class StringLiteralExpressionContext extends PrimaryExpressionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	STRING() {
	    return this.getToken(UVLJavaScriptParser.STRING, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterStringLiteralExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitStringLiteralExpression(this);
		}
	}


}

UVLJavaScriptParser.StringLiteralExpressionContext = StringLiteralExpressionContext;

class IntegerLiteralExpressionContext extends PrimaryExpressionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	INTEGER() {
	    return this.getToken(UVLJavaScriptParser.INTEGER, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterIntegerLiteralExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitIntegerLiteralExpression(this);
		}
	}


}

UVLJavaScriptParser.IntegerLiteralExpressionContext = IntegerLiteralExpressionContext;

class LiteralExpressionContext extends PrimaryExpressionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	reference() {
	    return this.getTypedRuleContext(ReferenceContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterLiteralExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitLiteralExpression(this);
		}
	}


}

UVLJavaScriptParser.LiteralExpressionContext = LiteralExpressionContext;

class AggregateFunctionContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_aggregateFunction;
    }


	 
		copyFrom(ctx) {
			super.copyFrom(ctx);
		}

}


class NumericAggregateFunctionExpressionContext extends AggregateFunctionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	numericAggregateFunction() {
	    return this.getTypedRuleContext(NumericAggregateFunctionContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterNumericAggregateFunctionExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitNumericAggregateFunctionExpression(this);
		}
	}


}

UVLJavaScriptParser.NumericAggregateFunctionExpressionContext = NumericAggregateFunctionExpressionContext;

class StringAggregateFunctionExpressionContext extends AggregateFunctionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	stringAggregateFunction() {
	    return this.getTypedRuleContext(StringAggregateFunctionContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterStringAggregateFunctionExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitStringAggregateFunctionExpression(this);
		}
	}


}

UVLJavaScriptParser.StringAggregateFunctionExpressionContext = StringAggregateFunctionExpressionContext;

class AvgAggregateFunctionExpressionContext extends AggregateFunctionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	avgAggregateFunction() {
	    return this.getTypedRuleContext(AvgAggregateFunctionContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterAvgAggregateFunctionExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitAvgAggregateFunctionExpression(this);
		}
	}


}

UVLJavaScriptParser.AvgAggregateFunctionExpressionContext = AvgAggregateFunctionExpressionContext;

class SumAggregateFunctionExpressionContext extends AggregateFunctionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	sumAggregateFunction() {
	    return this.getTypedRuleContext(SumAggregateFunctionContext,0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterSumAggregateFunctionExpression(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitSumAggregateFunctionExpression(this);
		}
	}


}

UVLJavaScriptParser.SumAggregateFunctionExpressionContext = SumAggregateFunctionExpressionContext;

class SumAggregateFunctionContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_sumAggregateFunction;
    }

	SUM_KEY() {
	    return this.getToken(UVLJavaScriptParser.SUM_KEY, 0);
	};

	OPEN_PAREN() {
	    return this.getToken(UVLJavaScriptParser.OPEN_PAREN, 0);
	};

	reference = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ReferenceContext);
	    } else {
	        return this.getTypedRuleContext(ReferenceContext,i);
	    }
	};

	CLOSE_PAREN() {
	    return this.getToken(UVLJavaScriptParser.CLOSE_PAREN, 0);
	};

	COMMA() {
	    return this.getToken(UVLJavaScriptParser.COMMA, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterSumAggregateFunction(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitSumAggregateFunction(this);
		}
	}


}



class AvgAggregateFunctionContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_avgAggregateFunction;
    }

	AVG_KEY() {
	    return this.getToken(UVLJavaScriptParser.AVG_KEY, 0);
	};

	OPEN_PAREN() {
	    return this.getToken(UVLJavaScriptParser.OPEN_PAREN, 0);
	};

	reference = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(ReferenceContext);
	    } else {
	        return this.getTypedRuleContext(ReferenceContext,i);
	    }
	};

	CLOSE_PAREN() {
	    return this.getToken(UVLJavaScriptParser.CLOSE_PAREN, 0);
	};

	COMMA() {
	    return this.getToken(UVLJavaScriptParser.COMMA, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterAvgAggregateFunction(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitAvgAggregateFunction(this);
		}
	}


}



class StringAggregateFunctionContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_stringAggregateFunction;
    }


	 
		copyFrom(ctx) {
			super.copyFrom(ctx);
		}

}


class LengthAggregateFunctionContext extends StringAggregateFunctionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	LEN_KEY() {
	    return this.getToken(UVLJavaScriptParser.LEN_KEY, 0);
	};

	OPEN_PAREN() {
	    return this.getToken(UVLJavaScriptParser.OPEN_PAREN, 0);
	};

	reference() {
	    return this.getTypedRuleContext(ReferenceContext,0);
	};

	CLOSE_PAREN() {
	    return this.getToken(UVLJavaScriptParser.CLOSE_PAREN, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterLengthAggregateFunction(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitLengthAggregateFunction(this);
		}
	}


}

UVLJavaScriptParser.LengthAggregateFunctionContext = LengthAggregateFunctionContext;

class NumericAggregateFunctionContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_numericAggregateFunction;
    }


	 
		copyFrom(ctx) {
			super.copyFrom(ctx);
		}

}


class CeilAggregateFunctionContext extends NumericAggregateFunctionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	CEIL_KEY() {
	    return this.getToken(UVLJavaScriptParser.CEIL_KEY, 0);
	};

	OPEN_PAREN() {
	    return this.getToken(UVLJavaScriptParser.OPEN_PAREN, 0);
	};

	reference() {
	    return this.getTypedRuleContext(ReferenceContext,0);
	};

	CLOSE_PAREN() {
	    return this.getToken(UVLJavaScriptParser.CLOSE_PAREN, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterCeilAggregateFunction(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitCeilAggregateFunction(this);
		}
	}


}

UVLJavaScriptParser.CeilAggregateFunctionContext = CeilAggregateFunctionContext;

class FloorAggregateFunctionContext extends NumericAggregateFunctionContext {

    constructor(parser, ctx) {
        super(parser);
        super.copyFrom(ctx);
    }

	FLOOR_KEY() {
	    return this.getToken(UVLJavaScriptParser.FLOOR_KEY, 0);
	};

	OPEN_PAREN() {
	    return this.getToken(UVLJavaScriptParser.OPEN_PAREN, 0);
	};

	reference() {
	    return this.getTypedRuleContext(ReferenceContext,0);
	};

	CLOSE_PAREN() {
	    return this.getToken(UVLJavaScriptParser.CLOSE_PAREN, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterFloorAggregateFunction(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitFloorAggregateFunction(this);
		}
	}


}

UVLJavaScriptParser.FloorAggregateFunctionContext = FloorAggregateFunctionContext;

class ReferenceContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_reference;
    }

	id = function(i) {
	    if(i===undefined) {
	        i = null;
	    }
	    if(i===null) {
	        return this.getTypedRuleContexts(IdContext);
	    } else {
	        return this.getTypedRuleContext(IdContext,i);
	    }
	};

	DOT = function(i) {
		if(i===undefined) {
			i = null;
		}
	    if(i===null) {
	        return this.getTokens(UVLJavaScriptParser.DOT);
	    } else {
	        return this.getToken(UVLJavaScriptParser.DOT, i);
	    }
	};


	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterReference(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitReference(this);
		}
	}


}



class IdContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_id;
    }

	ID_STRICT() {
	    return this.getToken(UVLJavaScriptParser.ID_STRICT, 0);
	};

	ID_NOT_STRICT() {
	    return this.getToken(UVLJavaScriptParser.ID_NOT_STRICT, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterId(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitId(this);
		}
	}


}



class FeatureTypeContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_featureType;
    }

	STRING_KEY() {
	    return this.getToken(UVLJavaScriptParser.STRING_KEY, 0);
	};

	INTEGER_KEY() {
	    return this.getToken(UVLJavaScriptParser.INTEGER_KEY, 0);
	};

	BOOLEAN_KEY() {
	    return this.getToken(UVLJavaScriptParser.BOOLEAN_KEY, 0);
	};

	REAL_KEY() {
	    return this.getToken(UVLJavaScriptParser.REAL_KEY, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterFeatureType(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitFeatureType(this);
		}
	}


}



class LanguageLevelContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_languageLevel;
    }

	majorLevel() {
	    return this.getTypedRuleContext(MajorLevelContext,0);
	};

	DOT() {
	    return this.getToken(UVLJavaScriptParser.DOT, 0);
	};

	minorLevel() {
	    return this.getTypedRuleContext(MinorLevelContext,0);
	};

	MUL() {
	    return this.getToken(UVLJavaScriptParser.MUL, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterLanguageLevel(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitLanguageLevel(this);
		}
	}


}



class MajorLevelContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_majorLevel;
    }

	BOOLEAN_KEY() {
	    return this.getToken(UVLJavaScriptParser.BOOLEAN_KEY, 0);
	};

	ARITHMETIC_KEY() {
	    return this.getToken(UVLJavaScriptParser.ARITHMETIC_KEY, 0);
	};

	TYPE_KEY() {
	    return this.getToken(UVLJavaScriptParser.TYPE_KEY, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterMajorLevel(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitMajorLevel(this);
		}
	}


}



class MinorLevelContext extends antlr4.ParserRuleContext {

    constructor(parser, parent, invokingState) {
        if(parent===undefined) {
            parent = null;
        }
        if(invokingState===undefined || invokingState===null) {
            invokingState = -1;
        }
        super(parent, invokingState);
        this.parser = parser;
        this.ruleIndex = UVLJavaScriptParser.RULE_minorLevel;
    }

	GROUP_CARDINALITY_KEY() {
	    return this.getToken(UVLJavaScriptParser.GROUP_CARDINALITY_KEY, 0);
	};

	FEATURE_CARDINALITY_KEY() {
	    return this.getToken(UVLJavaScriptParser.FEATURE_CARDINALITY_KEY, 0);
	};

	AGGREGATE_KEY() {
	    return this.getToken(UVLJavaScriptParser.AGGREGATE_KEY, 0);
	};

	STRING_CONSTRAINTS_KEY() {
	    return this.getToken(UVLJavaScriptParser.STRING_CONSTRAINTS_KEY, 0);
	};

	enterRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.enterMinorLevel(this);
		}
	}

	exitRule(listener) {
	    if(listener instanceof UVLJavaScriptParserListener ) {
	        listener.exitMinorLevel(this);
		}
	}


}




UVLJavaScriptParser.FeatureModelContext = FeatureModelContext; 
UVLJavaScriptParser.IncludesContext = IncludesContext; 
UVLJavaScriptParser.IncludeLineContext = IncludeLineContext; 
UVLJavaScriptParser.NamespaceContext = NamespaceContext; 
UVLJavaScriptParser.ImportsContext = ImportsContext; 
UVLJavaScriptParser.ImportLineContext = ImportLineContext; 
UVLJavaScriptParser.FeaturesContext = FeaturesContext; 
UVLJavaScriptParser.GroupContext = GroupContext; 
UVLJavaScriptParser.GroupSpecContext = GroupSpecContext; 
UVLJavaScriptParser.FeatureContext = FeatureContext; 
UVLJavaScriptParser.FeatureCardinalityContext = FeatureCardinalityContext; 
UVLJavaScriptParser.AttributesContext = AttributesContext; 
UVLJavaScriptParser.AttributeContext = AttributeContext; 
UVLJavaScriptParser.ValueAttributeContext = ValueAttributeContext; 
UVLJavaScriptParser.KeyContext = KeyContext; 
UVLJavaScriptParser.ValueContext = ValueContext; 
UVLJavaScriptParser.VectorContext = VectorContext; 
UVLJavaScriptParser.ConstraintAttributeContext = ConstraintAttributeContext; 
UVLJavaScriptParser.ConstraintListContext = ConstraintListContext; 
UVLJavaScriptParser.ConstraintsContext = ConstraintsContext; 
UVLJavaScriptParser.ConstraintLineContext = ConstraintLineContext; 
UVLJavaScriptParser.ConstraintContext = ConstraintContext; 
UVLJavaScriptParser.EquationContext = EquationContext; 
UVLJavaScriptParser.ExpressionContext = ExpressionContext; 
UVLJavaScriptParser.AdditiveExpressionContext = AdditiveExpressionContext; 
UVLJavaScriptParser.MultiplicativeExpressionContext = MultiplicativeExpressionContext; 
UVLJavaScriptParser.PrimaryExpressionContext = PrimaryExpressionContext; 
UVLJavaScriptParser.AggregateFunctionContext = AggregateFunctionContext; 
UVLJavaScriptParser.SumAggregateFunctionContext = SumAggregateFunctionContext; 
UVLJavaScriptParser.AvgAggregateFunctionContext = AvgAggregateFunctionContext; 
UVLJavaScriptParser.StringAggregateFunctionContext = StringAggregateFunctionContext; 
UVLJavaScriptParser.NumericAggregateFunctionContext = NumericAggregateFunctionContext; 
UVLJavaScriptParser.ReferenceContext = ReferenceContext; 
UVLJavaScriptParser.IdContext = IdContext; 
UVLJavaScriptParser.FeatureTypeContext = FeatureTypeContext; 
UVLJavaScriptParser.LanguageLevelContext = LanguageLevelContext; 
UVLJavaScriptParser.MajorLevelContext = MajorLevelContext; 
UVLJavaScriptParser.MinorLevelContext = MinorLevelContext; 

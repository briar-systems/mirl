# Cross-module inline bodies

offers: the bodies a module lets the inliners of other modules read (design 2.7)

a module's offer is a text of the module's own functions another module's inliner may expand (`inline.offered`),
each with its body as the module lowered it, and every typedef, debug entry and declaration that text names
(`mirl.ir.text.item`'s part). an importer binds the text into its own module before anything else reads it (`bind`,
the bind mode of `mirl.ir.text.parse`), so the bodies are available copies (`FunctionData.available`) its inliner
reads and the `available` legalisation drops. a symbol hidden from other images is offered, since the modules of one
build link into one image.

a body is written with the extensions its function names. the importer's function takes them with the body, whatever
its declaration states, so the importer's inliner expands the body only into a caller that names them all, by the rule
the offering module's follows (doc/analysis/inlining.md).

an offered function is a strong definition other objects see, neither weak, replaceable, merged nor exported, so
the link binds every reference to its name in another object to it or refuses a second definition of the name. an
importer's declaration of the name is therefore bound to this body at link time, whichever module the importer's
source named it through, and binding the body changes no call's target. a symbol the importer defines itself is
another matter: its own references never reach the link, so a body of that name, or a body naming it, would replace
or reach the importer's definition where the link reaches the offerer's.

what an offered body names is one of two kinds. a symbol another object may refer to and that one definition stands
for (`linked`: a binding other objects see, and no copy) is declared, and the importer's reference binds to it at
link time, a shared merged definition (`mirl.ir.linkage.Linkage.shared`) included. a copy of a merged definition
(`mirl.ir.linkage.copied`) is never declared: every object naming it holds one, and the link keeps one copy of each name and identity, so a body naming one carries it whole, through what it
names in turn (`assembled`). the importer takes a copy carried so as its own merged definition, or keeps the copy it
holds already, which every copy of the name stands for, since copies of one name and different identities are a
duplicate the link refuses. it compiles the copy where its code still names it once the inliner has run, and the
erasure of functions nothing names (`mirl.opt.prune`) takes it where nothing does. a function is offered only where
every symbol its text names is of one of the two kinds.

an offer is made of pieces, one per offered function: the function with its body, every merged definition it
carries, and every typedef, debug entry and declaration their text names, a text the bind mode reads on its own. an
importer chooses the pieces it binds from the names lists of the offers it reads before it reads any text
(`Choice`, `choose`): each piece whose function it declares, with the signature the piece states, and does not
define, read on the module as lowered so the choice does not depend on the order offers are added or bound in, and
each piece of any offer it reads whose function a chosen piece declares, so a copy reaches the importer's inliner with
the callees its own module's inliner would expand into it, whichever module they are offered by. which offers it
reads is the front end's to say: those of the modules a chosen piece declares the functions of. it then binds, in
order, each chosen piece that fits the module as it stands with those bound before it (`bind`): it holds the piece's
function as nothing or a bodiless declaration, each symbol the piece declares as nothing, a declaration or an
available copy, never its own definition nor a symbol of the other kind, each merged definition the piece carries as
nothing or a merged definition of its own, and each function of the piece's it holds with the signature the piece
states. a piece that does not fit is left out alone, its neighbours bound where they fit. a module whose own names
never meet another's binds every piece that serves it; only a name stated by `#[symbol]` in one module can meet
another module's name.

an importer whose declaration of a name states another signature declares a function the offerer does not define:
its source is wrong, the link binds the two anyway, and the call is made through the importer's own declaration, as
a build that binds no offer makes it. so a piece stating another signature for a function the importer holds does
not fit, and a piece whose own function the importer declares with another signature is not chosen.

an offer's names list, its index, holds a line per piece and a line per symbol each piece declares or carries. a
piece's line is, in order: the kind `BODY`; the offset and the length of its text in the offer's text, in decimal,
each followed by one space; its function's signature as a printer that names no type spells it; a tab (`SIGNED`);
its function's name. the lines after it, up to the next piece's, are the functions (`CALLED`) and globals (`READ`)
its text declares and the merged definitions it carries (`MERGED`): a function's line is the kind, its signature, a
tab and its name, and a global's is the kind and its name.

the text is made from the module before any pass runs on it, so it does not depend on the order in which modules are
compiled, and an offer read back from a cache is the offer the module's lowering made.

cost: per offered function one size measure, one writing of its text and of each merged definition it carries
nowhere, one writing of its piece and one spelling of its signature and of each function's its piece declares or
carries. an importer reads the names list once per offer it reads, spells the signature of each function it holds
that a piece names, and reads the text only of the pieces it binds.

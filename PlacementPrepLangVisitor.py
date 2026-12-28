# Generated from PlacementPrepLang.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .PlacementPrepLangParser import PlacementPrepLangParser
else:
    from PlacementPrepLangParser import PlacementPrepLangParser

# This class defines a complete generic visitor for a parse tree produced by PlacementPrepLangParser.

class PlacementPrepLangVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by PlacementPrepLangParser#program.
    def visitProgram(self, ctx:PlacementPrepLangParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PlacementPrepLangParser#company.
    def visitCompany(self, ctx:PlacementPrepLangParser.CompanyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PlacementPrepLangParser#student.
    def visitStudent(self, ctx:PlacementPrepLangParser.StudentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PlacementPrepLangParser#minCgpa.
    def visitMinCgpa(self, ctx:PlacementPrepLangParser.MinCgpaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PlacementPrepLangParser#maxBacklogs.
    def visitMaxBacklogs(self, ctx:PlacementPrepLangParser.MaxBacklogsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PlacementPrepLangParser#minTenth.
    def visitMinTenth(self, ctx:PlacementPrepLangParser.MinTenthContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PlacementPrepLangParser#minTwelfth.
    def visitMinTwelfth(self, ctx:PlacementPrepLangParser.MinTwelfthContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PlacementPrepLangParser#requiredSkills.
    def visitRequiredSkills(self, ctx:PlacementPrepLangParser.RequiredSkillsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PlacementPrepLangParser#cgpa.
    def visitCgpa(self, ctx:PlacementPrepLangParser.CgpaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PlacementPrepLangParser#backlogs.
    def visitBacklogs(self, ctx:PlacementPrepLangParser.BacklogsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PlacementPrepLangParser#tenth.
    def visitTenth(self, ctx:PlacementPrepLangParser.TenthContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PlacementPrepLangParser#twelfth.
    def visitTwelfth(self, ctx:PlacementPrepLangParser.TwelfthContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PlacementPrepLangParser#skills.
    def visitSkills(self, ctx:PlacementPrepLangParser.SkillsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PlacementPrepLangParser#skillList.
    def visitSkillList(self, ctx:PlacementPrepLangParser.SkillListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PlacementPrepLangParser#check.
    def visitCheck(self, ctx:PlacementPrepLangParser.CheckContext):
        return self.visitChildren(ctx)



del PlacementPrepLangParser
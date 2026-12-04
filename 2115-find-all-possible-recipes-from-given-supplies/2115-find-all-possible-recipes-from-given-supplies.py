class Solution:
    def findAllRecipes(self, recipes: list[str], ingredients: list[list[str]], supplies: list[str]) -> list[str]:
        supply = set(supplies)
        graph = {}
        indegree = {}

        for recipe, ing_list in zip(recipes, ingredients):
            indegree[recipe] = 0
            for ing in ing_list:
                if ing not in supply:
                    graph.setdefault(ing, []).append(recipe)
                    indegree[recipe] += 1

        queue = [r for r in recipes if indegree[r] == 0]
        ans = []

        for r in queue:
            ans.append(r)
            supply.add(r)
            for nxt in graph.get(r, []):
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)
        return ans
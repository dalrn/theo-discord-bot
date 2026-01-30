import discord
import asyncio
import requests
from discord.ext import commands

class covid(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.command()
    async def covid(self, ctx):#, *, countryName):
        try:
            url = f"https://coronavirus-19-api.herokuapp.com/countries/Indonesia"
            stats = requests.get(url)
            json_stats = stats.json()
            country = json_stats["country"]
            totalCases = json_stats["cases"]
            todayCases = json_stats["todayCases"]
            totalDeaths = json_stats["deaths"]
            todayDeaths = json_stats["todayDeaths"]
            recovered = json_stats["recovered"]
            active = json_stats["active"]
            critical = json_stats["critical"]
            casesPerOneMillion = json_stats["casesPerOneMillion"]
            deathsPerOneMillion = json_stats["deathsPerOneMillion"]
            totalTests = json_stats["totalTests"]
            testsPerOneMillion = json_stats["testsPerOneMillion"]   

            embed2 = discord.Embed(title=f"**COVID-19 Status Of {country}**", description="These Info May Not Be 100% Accurate :>", colour=discord.Color.dark_blue)
            embed2.add_field(name="**:hospital: Total Cases**", value=totalCases, inline=True)
            embed2.add_field(name="**:hospital: Today Cases**", value=todayCases, inline=True)
            embed2.add_field(name="**:skull: Total Deaths**", value=totalDeaths, inline=True)
            embed2.add_field(name="**:skull: Today Deaths**", value=todayDeaths, inline=True)
            embed2.add_field(name="**:two_hearts: Recovered**", value=recovered, inline=True)
            embed2.add_field(name="**:warning: Active**", value=active, inline=True)
            embed2.add_field(name="**:bangbang: Critical**", value=critical, inline=True)
            embed2.add_field(name="**:globe_with_meridians: Cases Per One Million**", value=casesPerOneMillion, inline=True)
            embed2.add_field(name="**:globe_with_meridians: Deaths Per One Million**", value=deathsPerOneMillion, inline=True)
            embed2.add_field(name="**:stethoscope: Total Tests**", value=totalTests, inline=True)
            embed2.add_field(name="**:stethoscope: Tests Per One Million**", value=testsPerOneMillion, inline=True)

            embed2.set_thumbnail(url="https://innovativegenomics.org/wp-content/uploads/2020/04/red-and-sky-blue.png")
            await ctx.send(embed=embed2)

        except:
            embed3 = discord.Embed(title="...what kind of country is that??", colour=discord.Color.red, timestamp=ctx.message.created_at)
            embed3.set_author(name="Error!")
            await ctx.send(embed=embed3)


def setup(client):
    client.add_cog(covid(client))
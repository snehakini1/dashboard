import plotly.graph_objects as go
import pandas as pd


def code_mapping(df, src, targ):
    return None


def make_sankey(df, src, targ, vals):
    """
    A wrapper function to create a Sankey diagram from a dataframe

    :param df: Input dataframe
    :param src: Name of the source node column
    :param targ: Name of the target node column
    :param vals: Name of the values column
    :return: A new dataframe where labels have been encoded + list of labels
    """

    df, labels = code_mapping(df, src, targ)

    link = {'source': df.source, 'target': df.target, 'value': df.value}
    node = {'label': labels}

    sk = go.Sankey(link=link, node=node)
    fig = go.Figure(sk)
    fig.show()
    return df
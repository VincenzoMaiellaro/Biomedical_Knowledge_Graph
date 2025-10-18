"""
Modules for building and integrating the Biomedical Knowledge Graph.

This package contains modules for:
- Configuration of paths and project constants (config.py)
- Loading and mapping data sources (data_loaders.py)
- Building the NetworkX graph (graph_builder.py)
- Generating statistics and reports (statistics.py)
- Exporting graph in various formats (exporters.py)
"""

__version__ = "1.0.0"
__author__ = "FDSML 2024/25"

# Export main modules
from . import config
from . import data_loaders
from . import graph_builder
from . import statistics
from . import exporters

# Export main functions/classes for easier import
from .data_loaders import (
    load_doid_synonyms,
    load_mesh_terms,
    align_diseases,
    load_hetionet_nodes,
    load_hetionet_edges
)

from .graph_builder import (
    GraphBuilder,
    build_knowledge_graph
)

from .statistics import (
    GraphStatistics,
    OriginalSourcesAnalyzer,
    update_original_sources_with_processed_stats
)

from .exporters import (
    GraphExporter,
    export_networkx_graph
)

from .config import (
    ensure_directories,
    GRAFO_NX,
    GRAPH_STATS_JSON,
    ORIGINAL_SOURCES_STATS_JSON
)

__all__ = [
    # Moduli
    'config',
    'data_loaders',
    'graph_builder',
    'statistics',
    'exporters',
    
    # Funzioni data_loaders
    'load_doid_synonyms',
    'load_mesh_terms',
    'align_diseases',
    'load_hetionet_nodes',
    'load_hetionet_edges',
    
    # Classi e funzioni graph_builder
    'GraphBuilder',
    'build_knowledge_graph',
    
    # Classi e funzioni statistics
    'GraphStatistics',
    'OriginalSourcesAnalyzer',
    'update_original_sources_with_processed_stats',
    
    # Classi e funzioni exporters
    'GraphExporter',
    'export_networkx_graph',
    
    # Funzioni e costanti config
    'ensure_directories',
    'GRAFO_NX',
    'GRAPH_STATS_JSON',
    'ORIGINAL_SOURCES_STATS_JSON',
]

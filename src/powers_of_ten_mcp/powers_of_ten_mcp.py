"""
Powers of Ten / Scale Orders MCP Server

Three-layer architecture for zero-cost scale aesthetic composition:
- Layer 1: Pure taxonomy (scale orders, characteristic phenomena, instruments)
- Layer 2: Deterministic mapping (intent → parameters, scale vocabulary)
- Layer 3: Claude synthesis interface

Phase 2.7+: Inverse decomposition (description → 5D coordinates)
    - decompose_scale_from_description: text → keyword match → softmax blend → coords
    - validate_scale_decomposition_fidelity: round-trip self-test

Phase 2.6: Rhythmic presets with 5 curated oscillation patterns
    - zoom_pulse (16):          human_body ↔ cellular (body ↔ micro)
    - cosmic_breathing (30):    subatomic ↔ observable_universe (full range, LCM hub)
    - landscape_drift (22):     room_interior ↔ continental (human ↔ geographic)
    - micro_macro_toggle (18):  molecular ↔ planetary (chemistry ↔ astronomy)
    - architectural_scan (24):  material_grain ↔ urban_district (texture ↔ city)

Phase 2.7: Attractor visualization prompt generation
    - 7 discovered/curated attractor presets from Tier 4D analysis

Inspired by Charles and Ray Eames' "Powers of Ten" (1977) — the
foundational visualization of scale relationships. Every other aesthetic
domain operates at SOME scale; this server provides the scale axis
that contextualizes all of them.

Based on SI prefixes, astronomical units, microscopy resolution limits,
and the characteristic phenomena that emerge at each scale order.
"""

from fastmcp import FastMCP
import json
import math
import re
from typing import Dict, List, Any, Optional

mcp = FastMCP("Powers of Ten")


# ============================================================================
# LAYER 1: SCALE TAXONOMY (0 TOKENS)
# ============================================================================

# Scale orders — each order of magnitude with its characteristic phenomena
SCALE_ORDERS = {
    "subatomic": {
        "name": "Subatomic / Quantum",
        "scale_range": "10⁻¹⁸ to 10⁻¹⁵ m",
        "si_prefix": "atto- to femto-",
        "characteristic_size": "quarks, electrons, atomic nuclei",
        "phenomena": [
            "quantum probability clouds replacing definite position",
            "wave-particle duality — matter as standing wave pattern",
            "strong nuclear force binding quarks into protons/neutrons",
            "virtual particle pairs flickering in and out of existence",
            "colour charge and gluon exchange between quarks"
        ],
        "visualization_challenge": "nothing is solid — probability densities, orbitals, fields",
        "instruments": ["particle accelerator", "cloud chamber", "scintillation detector"],
        "color_palette": ["quantum blue", "probability violet", "energy white", "void black", "gluon red-green-blue"],
        "reference_objects": "proton (10⁻¹⁵ m), electron cloud (~10⁻¹⁸ m)"
    },
    "atomic": {
        "name": "Atomic",
        "scale_range": "10⁻¹² to 10⁻¹⁰ m",
        "si_prefix": "pico- to ångström",
        "characteristic_size": "individual atoms, small molecules",
        "phenomena": [
            "electron orbitals defining chemical bonding geometry",
            "covalent and ionic bonds creating molecular architecture",
            "crystal lattice periodicity in solid materials",
            "van der Waals interactions between neutral atoms",
            "atomic force microscopy revealing individual atom bumps"
        ],
        "visualization_challenge": "individual atoms visible as spheres, bonds as sticks, orbitals as clouds",
        "instruments": ["scanning tunnelling microscope", "atomic force microscope", "X-ray crystallography"],
        "color_palette": ["orbital blue-grey", "bond white", "lattice silver", "element-coded CPK colours", "electron cloud pale blue"],
        "reference_objects": "carbon atom (70 pm), water molecule (275 pm), DNA helix width (2 nm)"
    },
    "molecular": {
        "name": "Molecular / Nanoscale",
        "scale_range": "10⁻⁹ to 10⁻⁷ m",
        "si_prefix": "nano- to sub-micro",
        "characteristic_size": "proteins, viruses, nanoparticles",
        "phenomena": [
            "protein folding creating functional three-dimensional machinery",
            "lipid bilayers self-assembling into cell membranes",
            "virus capsid geometry — icosahedral symmetry at nanoscale",
            "molecular motors (kinesin, ATP synthase) as nanomachines",
            "quantum dots and nanoparticles with size-dependent optical properties"
        ],
        "visualization_challenge": "complex 3D structures, ribbon diagrams, surface representations",
        "instruments": ["cryo-electron microscopy", "transmission electron microscope", "fluorescence microscopy"],
        "color_palette": ["protein ribbon colours", "lipid yellow", "membrane cross-section", "capsid geometric", "nanoparticle fluorescent"],
        "reference_objects": "ribosome (25 nm), virus (100 nm), cell membrane (7 nm thick)"
    },
    "cellular": {
        "name": "Cellular",
        "scale_range": "10⁻⁶ to 10⁻⁴ m",
        "si_prefix": "micro-",
        "characteristic_size": "cells, organelles, microorganisms",
        "phenomena": [
            "cell division — mitotic spindle organizing chromosome separation",
            "organelle compartmentalization — nucleus, mitochondria, ER",
            "cytoskeletal dynamics — actin filaments and microtubules",
            "diatom frustule geometry — silica architecture at cellular scale",
            "bacterial colonies forming biofilm communities"
        ],
        "visualization_challenge": "light microscopy resolution, staining revealing internal structure",
        "instruments": ["optical microscope", "confocal microscope", "phase contrast microscope"],
        "color_palette": ["H&E stain pink-purple", "fluorescent green", "DAPI blue nuclei", "phase contrast grey", "DIC prism colours"],
        "reference_objects": "red blood cell (7 μm), human hair (70 μm), amoeba (500 μm)"
    },
    "tissue_organ": {
        "name": "Tissue / Small Organism",
        "scale_range": "10⁻³ to 10⁻¹ m",
        "si_prefix": "milli- to deci-",
        "characteristic_size": "visible structures, small organisms, organs",
        "phenomena": [
            "tissue architecture — repeating cellular units forming functional layers",
            "vascular networks branching in fractal patterns",
            "insect compound eye — thousands of ommatidia at millimetre scale",
            "leaf venation patterns — hierarchical transport networks",
            "fingerprint ridge patterns — dermatoglyphic uniqueness"
        ],
        "visualization_challenge": "naked eye or hand lens, cross-sections, dissection",
        "instruments": ["hand lens", "dissecting microscope", "macro photography", "micro-CT scanner"],
        "color_palette": ["tissue pink", "vascular red", "leaf green", "chitin amber", "bone white"],
        "reference_objects": "ant (2 mm), fingertip (15 mm), human eye (25 mm)"
    },
    "human_body": {
        "name": "Human Body / Object",
        "scale_range": "10⁰ to 10¹ m",
        "si_prefix": "metre to deca-",
        "characteristic_size": "human scale — bodies, furniture, tools",
        "phenomena": [
            "bilateral symmetry of vertebrate body plan",
            "facial recognition — identity encoded in millimetre variations",
            "hand-object interaction — grasp, tool use, gesture",
            "postural dynamics — standing, walking, reaching",
            "personal space — proxemic distances for social interaction"
        ],
        "visualization_challenge": "direct perception — this is our native scale",
        "instruments": ["naked eye", "camera", "tape measure"],
        "color_palette": ["skin tones", "fabric colours", "material natural", "studio neutral", "environment ambient"],
        "reference_objects": "human hand (20 cm), human height (1.7 m), dining table (2 m)"
    },
    "room_interior": {
        "name": "Room / Interior",
        "scale_range": "10¹ to 10² m",
        "si_prefix": "deca- to hecto-",
        "characteristic_size": "rooms, small buildings, courtyards",
        "phenomena": [
            "architectural proportion — ceiling height to floor area ratio",
            "natural light penetration through window apertures",
            "acoustic character defined by room volume and surface materials",
            "furniture arrangement creating social space and circulation",
            "material texture visible at architectural surface scale"
        ],
        "visualization_challenge": "wide angle, perspective correction, interior photography",
        "instruments": ["wide-angle lens", "architectural photography", "floor plan"],
        "color_palette": ["architectural material", "daylight white", "warm interior", "shadow cool", "accent colour"],
        "reference_objects": "bedroom (4 m), house (10 m), church nave (30 m)"
    },
    "building_block": {
        "name": "Building / City Block",
        "scale_range": "10² to 10³ m",
        "si_prefix": "hecto- to kilo-",
        "characteristic_size": "large buildings, city blocks, stadiums",
        "phenomena": [
            "facade rhythm — repeating window bays, floor lines, structural grid",
            "street canyon effect — building height to street width ratio",
            "shadow patterns cast by large structures across ground plane",
            "pedestrian flow patterns visible at block scale",
            "rooftop geography — mechanical systems, terraces, green roofs"
        ],
        "visualization_challenge": "elevated viewpoint, aerial oblique, street-level panorama",
        "instruments": ["drone photography", "tilt-shift lens", "architectural model"],
        "color_palette": ["concrete grey", "glass blue-green", "brick red", "rooftop mechanical", "street asphalt"],
        "reference_objects": "football pitch (100 m), city block (200 m), skyscraper height (300 m)"
    },
    "urban_district": {
        "name": "Urban District / Neighbourhood",
        "scale_range": "10³ to 10⁴ m",
        "si_prefix": "kilo-",
        "characteristic_size": "districts, parks, river crossings",
        "phenomena": [
            "urban fabric pattern — street grid, block structure, green space",
            "transportation network visible — roads, rail, waterways",
            "land use zones — residential, commercial, industrial, park",
            "river meander and waterfront interface with built environment",
            "canopy cover variation across socioeconomic zones"
        ],
        "visualization_challenge": "high aerial, early satellite, city map scale",
        "instruments": ["aerial photography", "satellite imagery", "GIS mapping"],
        "color_palette": ["urban grey", "park green", "water blue", "roof variety", "road network dark"],
        "reference_objects": "Central Park NYC (4 km long), airport runway (3 km)"
    },
    "metropolitan": {
        "name": "Metropolitan / Regional",
        "scale_range": "10⁴ to 10⁵ m",
        "si_prefix": "tens of km",
        "characteristic_size": "cities, mountain ranges, large lakes",
        "phenomena": [
            "urban heat island visible in thermal imagery",
            "watershed boundaries — drainage patterns visible from altitude",
            "geological formations — fault lines, volcanic cones, river deltas",
            "agricultural patchwork — field boundaries, crop rotation visible",
            "cloud shadow patterns moving across landscape"
        ],
        "visualization_challenge": "high-altitude aerial, satellite, topographic map",
        "instruments": ["satellite multispectral", "radar altimetry", "topographic survey"],
        "color_palette": ["terrain natural", "vegetation NDVI green", "water dark blue", "urban grey cluster", "agricultural gold-green"],
        "reference_objects": "London (50 km across), Lake Geneva (70 km long)"
    },
    "continental": {
        "name": "Continental / Tectonic",
        "scale_range": "10⁵ to 10⁷ m",
        "si_prefix": "hundreds to thousands of km",
        "characteristic_size": "mountain ranges, ocean basins, continental masses",
        "phenomena": [
            "tectonic plate boundaries — subduction zones, rift valleys, transform faults",
            "ocean current systems — Gulf Stream, thermohaline circulation visible",
            "atmospheric circulation patterns — Hadley cells, jet streams",
            "continental shelf edge — bathymetric drop to abyssal plain",
            "ice sheet extent — Antarctic and Greenland ice visible from space"
        ],
        "visualization_challenge": "orbital photography, whole-Earth sensing, globe projection",
        "instruments": ["Earth observation satellite", "ocean buoy network", "seismograph network"],
        "color_palette": ["ocean deep blue", "continental green-brown", "ice white", "desert tan", "atmosphere blue haze"],
        "reference_objects": "Himalayas (2500 km), Atlantic Ocean (5000 km), Africa (8000 km N-S)"
    },
    "planetary": {
        "name": "Planetary",
        "scale_range": "10⁷ to 10¹⁰ m",
        "si_prefix": "mega- (Earth diameter ~10⁷ m)",
        "characteristic_size": "planets, moons, Earth-Moon distance",
        "phenomena": [
            "planetary sphere — curvature visible, atmosphere as thin shell",
            "day-night terminator line crossing planetary surface",
            "ring systems — Saturn's rings as kilometre-thin disc",
            "volcanic activity visible from orbit — plume, lava flow",
            "tidal interactions between planet and moon"
        ],
        "visualization_challenge": "space photography, planetary science imagery, artist reconstruction",
        "instruments": ["space telescope", "planetary probe", "orbital camera"],
        "color_palette": ["Earth blue-white-green", "Mars rust", "Jupiter banded", "Saturn gold", "Moon grey"],
        "reference_objects": "Earth (12,742 km), Moon (3,474 km), Earth-Moon distance (384,400 km)"
    },
    "stellar": {
        "name": "Stellar / Solar System",
        "scale_range": "10¹⁰ to 10¹⁴ m",
        "si_prefix": "AU (astronomical unit, 1.5×10¹¹ m)",
        "characteristic_size": "solar system, Oort cloud, stellar distances",
        "phenomena": [
            "planetary orbits — Keplerian ellipses around central star",
            "solar wind and heliosphere boundary with interstellar medium",
            "asteroid belt as debris zone between planetary orbits",
            "cometary orbits — extreme eccentricity, tail formation near star",
            "stellar magnitude and spectral classification"
        ],
        "visualization_challenge": "vast emptiness — accurate scale means planets invisible",
        "instruments": ["space telescope", "radio telescope", "interplanetary probe"],
        "color_palette": ["stellar classification colours", "void black", "nebula emission", "solar corona white-gold", "planet dots"],
        "reference_objects": "Sun diameter (1.4M km), Earth orbit (300M km), Pluto orbit (12B km)"
    },
    "galactic": {
        "name": "Galactic",
        "scale_range": "10¹⁷ to 10²¹ m",
        "si_prefix": "light-years (ly), kiloparsec (kpc)",
        "characteristic_size": "star clusters, nebulae, spiral arms, galaxy",
        "phenomena": [
            "spiral arm structure — density waves creating star-forming regions",
            "globular clusters — ancient spherical star swarms orbiting galaxy",
            "emission nebulae — ionized gas glowing from embedded hot stars",
            "dark nebulae — dust clouds silhouetted against stellar background",
            "galactic centre — supermassive black hole, dense stellar core"
        ],
        "visualization_challenge": "deep sky photography, long exposure, false colour for wavelengths",
        "instruments": ["large optical telescope", "radio interferometer", "X-ray observatory"],
        "color_palette": ["nebula emission red-pink", "reflection blue", "star field white-gold", "dust lane dark", "core yellow-white"],
        "reference_objects": "Orion Nebula (24 ly), Milky Way (100,000 ly), Andromeda (2.5M ly)"
    },
    "cosmic": {
        "name": "Cosmic / Observable Universe",
        "scale_range": "10²² to 10²⁶ m",
        "si_prefix": "megaparsec (Mpc), gigaparsec (Gpc)",
        "characteristic_size": "galaxy clusters, cosmic web, observable universe",
        "phenomena": [
            "cosmic web — filaments and voids in large-scale structure",
            "galaxy clusters — thousands of galaxies gravitationally bound",
            "cosmic microwave background — relic radiation from Big Bang",
            "dark energy expansion — accelerating separation of galaxy clusters",
            "gravitational lensing — spacetime curvature bending light paths"
        ],
        "visualization_challenge": "simulation visualization, redshift surveys, CMB maps",
        "instruments": ["space telescope arrays", "CMB satellite", "gravitational wave detector"],
        "color_palette": ["CMB temperature colours", "redshift red", "void black", "filament blue-white", "lensing arc blue"],
        "reference_objects": "Virgo Cluster (54 Mly), observable universe (93 Bly diameter)"
    },
}

# Additional scale-related concepts
SCALE_PHENOMENA = {
    "fractal_self_similarity": {
        "description": "Patterns that repeat across multiple scale orders",
        "examples": ["coastline roughness", "bronchial tree branching", "galaxy distribution filaments", "river drainage networks"],
        "scale_range": "operates across 3-8 orders of magnitude"
    },
    "emergent_properties": {
        "description": "Properties that appear only at specific scales and don't exist at smaller scales",
        "examples": ["wetness (molecular → macro)", "consciousness (neuron → brain)", "weather (molecular → atmospheric)", "market behaviour (individual → economy)"],
        "scale_range": "each emergence has characteristic scale threshold"
    },
    "resolution_limits": {
        "description": "Physical limits on observation at each scale",
        "examples": ["diffraction limit (optical ~200 nm)", "Heisenberg uncertainty (subatomic)", "cosmic horizon (light travel time)", "atmospheric seeing (ground telescope ~1 arcsec)"],
        "scale_range": "instrument-dependent"
    },
    "scale_transitions": {
        "description": "Boundaries where physics changes character",
        "examples": ["quantum → classical (~100 nm)", "molecular → continuum (~1 μm)", "laminar → turbulent (Reynolds number)", "Newtonian → relativistic (v → c)"],
        "scale_range": "sharp boundaries between scale regimes"
    },
}

OBSERVATION_INSTRUMENTS = {
    "naked_eye": {"range": "~0.1 mm to ~10 km", "scale_orders": ["tissue_organ", "human_body", "room_interior", "building_block"]},
    "hand_lens": {"range": "~50 μm to ~5 mm", "scale_orders": ["cellular", "tissue_organ"]},
    "optical_microscope": {"range": "~200 nm to ~1 mm", "scale_orders": ["molecular", "cellular", "tissue_organ"]},
    "electron_microscope": {"range": "~0.1 nm to ~10 μm", "scale_orders": ["atomic", "molecular", "cellular"]},
    "scanning_probe": {"range": "~0.01 nm to ~100 nm", "scale_orders": ["subatomic", "atomic", "molecular"]},
    "drone_aerial": {"range": "~1 m to ~5 km", "scale_orders": ["building_block", "urban_district"]},
    "satellite": {"range": "~1 m to ~10000 km", "scale_orders": ["building_block", "urban_district", "metropolitan", "continental"]},
    "telescope_optical": {"range": "~1 AU to ~1 Gpc", "scale_orders": ["planetary", "stellar", "galactic", "cosmic"]},
    "radio_telescope": {"range": "~1 AU to ~10 Gpc", "scale_orders": ["stellar", "galactic", "cosmic"]},
    "particle_accelerator": {"range": "~10⁻¹⁸ to 10⁻¹⁵ m", "scale_orders": ["subatomic"]},
}


# ============================================================================
# 5D Parameter Space
# ============================================================================

SCALE_PARAMETER_NAMES = [
    "scale_position",       # 0 = subatomic → 1 = observable universe
    "detail_density",       # 0 = sparse/empty → 1 = maximally dense/complex
    "observation_intimacy", # 0 = detached/survey → 1 = immersed/close examination
    "temporal_rate",        # 0 = geological/cosmological time → 1 = quantum/femtosecond events
    "boundary_sharpness",   # 0 = continuous/fuzzy transitions → 1 = sharp discrete objects
]

SCALE_PARAMETER_BOUNDS = [0.0, 1.0]
SCALE_DIMENSIONALITY = 5


# ============================================================================
# 15 Canonical Scale States
# ============================================================================

SCALE_CANONICAL_STATES: Dict[str, Dict[str, float]] = {
    "subatomic": {
        "scale_position": 0.00, "detail_density": 0.30, "observation_intimacy": 0.90,
        "temporal_rate": 1.00, "boundary_sharpness": 0.05,
    },
    "atomic": {
        "scale_position": 0.07, "detail_density": 0.50, "observation_intimacy": 0.85,
        "temporal_rate": 0.90, "boundary_sharpness": 0.30,
    },
    "molecular": {
        "scale_position": 0.13, "detail_density": 0.75, "observation_intimacy": 0.80,
        "temporal_rate": 0.75, "boundary_sharpness": 0.50,
    },
    "cellular": {
        "scale_position": 0.20, "detail_density": 0.85, "observation_intimacy": 0.75,
        "temporal_rate": 0.55, "boundary_sharpness": 0.60,
    },
    "tissue_organ": {
        "scale_position": 0.30, "detail_density": 0.80, "observation_intimacy": 0.65,
        "temporal_rate": 0.45, "boundary_sharpness": 0.70,
    },
    "human_body": {
        "scale_position": 0.40, "detail_density": 0.70, "observation_intimacy": 0.60,
        "temporal_rate": 0.40, "boundary_sharpness": 0.80,
    },
    "room_interior": {
        "scale_position": 0.47, "detail_density": 0.65, "observation_intimacy": 0.55,
        "temporal_rate": 0.35, "boundary_sharpness": 0.75,
    },
    "building_block": {
        "scale_position": 0.53, "detail_density": 0.60, "observation_intimacy": 0.40,
        "temporal_rate": 0.30, "boundary_sharpness": 0.70,
    },
    "urban_district": {
        "scale_position": 0.60, "detail_density": 0.55, "observation_intimacy": 0.30,
        "temporal_rate": 0.25, "boundary_sharpness": 0.60,
    },
    "metropolitan": {
        "scale_position": 0.67, "detail_density": 0.50, "observation_intimacy": 0.25,
        "temporal_rate": 0.20, "boundary_sharpness": 0.50,
    },
    "continental": {
        "scale_position": 0.75, "detail_density": 0.45, "observation_intimacy": 0.15,
        "temporal_rate": 0.10, "boundary_sharpness": 0.40,
    },
    "planetary": {
        "scale_position": 0.82, "detail_density": 0.35, "observation_intimacy": 0.10,
        "temporal_rate": 0.08, "boundary_sharpness": 0.55,
    },
    "stellar": {
        "scale_position": 0.88, "detail_density": 0.25, "observation_intimacy": 0.08,
        "temporal_rate": 0.05, "boundary_sharpness": 0.30,
    },
    "galactic": {
        "scale_position": 0.94, "detail_density": 0.40, "observation_intimacy": 0.05,
        "temporal_rate": 0.02, "boundary_sharpness": 0.20,
    },
    "cosmic": {
        "scale_position": 1.00, "detail_density": 0.50, "observation_intimacy": 0.02,
        "temporal_rate": 0.01, "boundary_sharpness": 0.10,
    },
}


# ============================================================================
# 6 Visual Types
# ============================================================================

SCALE_VISUAL_TYPES = {
    "quantum_field": {
        "center": {
            "scale_position": 0.05, "detail_density": 0.40, "observation_intimacy": 0.88,
            "temporal_rate": 0.95, "boundary_sharpness": 0.15,
        },
        "keywords": [
            "probability density clouds replacing solid matter",
            "wave-function interference patterns in false colour",
            "quantum tunnelling visualized as ghostly penetration through barriers",
            "orbital lobes defining chemical bonding geometry",
            "energy level transitions as spectral line emission",
        ],
        "optical": {"finish": "probability_glow", "scatter": "wave_interference", "transparency": "quantum_superposition"},
        "color_associations": ["orbital blue", "probability violet", "energy white", "void black", "spectral line colours"],
    },
    "molecular_machinery": {
        "center": {
            "scale_position": 0.16, "detail_density": 0.80, "observation_intimacy": 0.78,
            "temporal_rate": 0.65, "boundary_sharpness": 0.55,
        },
        "keywords": [
            "protein ribbon diagrams showing secondary structure helices and sheets",
            "cell membrane bilayer in cross-section with embedded channel proteins",
            "virus capsid icosahedral geometry with surface protein spikes",
            "molecular motor stepping along cytoskeletal filament track",
            "cryo-EM density map at near-atomic resolution",
        ],
        "optical": {"finish": "ribbon_smooth", "scatter": "EM_density", "transparency": "bilayer_cross_section"},
        "color_associations": ["protein ribbon colours", "membrane yellow", "DNA blue-orange", "fluorescent marker colours", "EM grey-gold"],
    },
    "living_texture": {
        "center": {
            "scale_position": 0.28, "detail_density": 0.82, "observation_intimacy": 0.70,
            "temporal_rate": 0.50, "boundary_sharpness": 0.65,
        },
        "keywords": [
            "microscope field showing stained tissue with cellular architecture",
            "diatom frustule silica geometry under optical microscope",
            "leaf cross-section revealing palisade and spongy mesophyll layers",
            "insect compound eye close-up showing individual ommatidial facets",
            "fingerprint ridge detail at dermatoglyphic analysis scale",
        ],
        "optical": {"finish": "histological_stain", "scatter": "phase_contrast", "transparency": "thin_section_transmitted"},
        "color_associations": ["H&E pink-purple", "fluorescent green", "phase grey", "cuticle amber", "chlorophyll green"],
    },
    "human_habitation": {
        "center": {
            "scale_position": 0.47, "detail_density": 0.66, "observation_intimacy": 0.50,
            "temporal_rate": 0.35, "boundary_sharpness": 0.78,
        },
        "keywords": [
            "architectural interior with human figures establishing scale reference",
            "material surface textures visible — wood grain, stone, fabric weave",
            "natural light entering through window apertures creating modelling",
            "furniture and objects arranged in functional spatial composition",
            "human body as universal scale reference in built environment",
        ],
        "optical": {"finish": "architectural_material", "scatter": "natural_window_light", "transparency": "glass_partition"},
        "color_associations": ["material natural tones", "daylight white", "warm interior", "shadow cool blue", "skin tones"],
    },
    "geographic_survey": {
        "center": {
            "scale_position": 0.68, "detail_density": 0.50, "observation_intimacy": 0.22,
            "temporal_rate": 0.18, "boundary_sharpness": 0.52,
        },
        "keywords": [
            "aerial view revealing land-use pattern and urban fabric",
            "river drainage network visible as fractal branching pattern",
            "geological formation — fault lines, volcanic cones, sedimentary layers",
            "atmospheric haze creating depth layering across landscape",
            "cloud shadow patterns drifting across terrain surface",
        ],
        "optical": {"finish": "atmospheric_haze", "scatter": "terrain_diffuse", "transparency": "atmosphere_layered"},
        "color_associations": ["terrain brown-green", "water dark blue", "urban grey", "agricultural gold", "atmosphere blue-white"],
    },
    "cosmic_deep": {
        "center": {
            "scale_position": 0.92, "detail_density": 0.42, "observation_intimacy": 0.05,
            "temporal_rate": 0.03, "boundary_sharpness": 0.18,
        },
        "keywords": [
            "deep-sky field with galaxies as luminous smears across void",
            "nebula emission in hydrogen-alpha red and OIII blue-green",
            "cosmic web filament structure connecting galaxy cluster nodes",
            "gravitational lensing arcs curving light around massive cluster",
            "star field background — thousands of point sources at varying brightness",
        ],
        "optical": {"finish": "deep_sky_exposure", "scatter": "nebula_emission", "transparency": "interstellar_medium"},
        "color_associations": ["nebula red-pink", "reflection blue", "star white-gold", "void black", "lensing arc cyan"],
    },
}


# ============================================================================
# Visual Vocabulary
# ============================================================================

SCALE_VISUAL_VOCABULARY = {
    "scale_character": [
        "quantum probability field — nothing solid, all potential",
        "atomic lattice — discrete spheres in geometric arrangement",
        "molecular architecture — complex 3D folded structures",
        "cellular compartment — membranes enclosing functional units",
        "tissue texture — repeating cellular patterns forming surface",
        "object and body — the familiar, graspable, human-proportioned",
        "built environment — architecture, streets, spatial enclosure",
        "geographic pattern — land use, drainage, terrain from above",
        "planetary sphere — curvature visible, atmosphere as thin skin",
        "stellar void — points of light in vast emptiness",
        "galactic structure — spiral arms, nebulae, star clusters",
        "cosmic web — filaments connecting galaxy clusters across void",
    ],
    "observation_mode": [
        "simulated reconstruction — no direct observation possible",
        "scanning probe — feeling atomic surface one point at a time",
        "electron microscopy — beam interaction creating contrast image",
        "optical microscopy — visible light revealing micro-structure",
        "macro photography — close but naked-eye accessible",
        "direct perception — unmediated human visual experience",
        "architectural photography — wide angle, perspective corrected",
        "aerial survey — elevated viewpoint revealing pattern",
        "satellite remote sensing — multispectral orbital observation",
        "telescope deep field — long exposure gathering ancient photons",
    ],
    "emptiness_density": [
        "dense quantum field — virtual particles filling all space",
        "close-packed crystalline — atoms touching in lattice array",
        "crowded molecular — organelles packed within cell volume",
        "textured surface — features at every point across field",
        "moderate occupation — objects placed in navigable space",
        "sparse placement — buildings in landscape with gaps between",
        "thinning — individual features separated by distance",
        "mostly void — rare objects in vast emptiness",
        "essentially empty — cosmic void with rare filament crossing",
    ],
    "time_perception": [
        "cosmological — billions of years as single frame",
        "geological — millions of years of erosion and uplift",
        "ecological — decades to centuries of succession",
        "human — seconds to years of lived experience",
        "physiological — milliseconds of nerve impulse and heartbeat",
        "cellular — minutes to hours of division and signalling",
        "molecular — nanoseconds of protein folding and enzyme catalysis",
        "quantum — femtoseconds of electron orbital transitions",
    ],
    "boundary_quality": [
        "fuzzy probability — no definite edge, only likelihood gradient",
        "soft gradient — continuous transition between regions",
        "semi-defined — boundaries present but blurred by resolution",
        "clear but organic — cell membranes, tissue boundaries, coastlines",
        "sharp man-made — walls, roads, property lines, building edges",
        "hard geometric — crystal faces, engineered surfaces, cut stone",
    ],
}


# ============================================================================
# Phase 2.6 Rhythmic Presets
# ============================================================================

SCALE_RHYTHMIC_PRESETS = {
    "zoom_pulse": {
        "period": 16,
        "state_a": "human_body",
        "state_b": "cellular",
        "pattern": "sinusoidal",
        "description": (
            "Human scale zooming into cellular world and back — "
            "the microscope dive from body to cell. "
            "Shared period 16 with patina/grading/botanical."
        ),
    },
    "micro_macro_toggle": {
        "period": 18,
        "state_a": "molecular",
        "state_b": "planetary",
        "pattern": "sinusoidal",
        "description": (
            "Molecular chemistry to planetary astronomy — "
            "the full science-class scale jump. "
            "Shared period 18 with nuclear/splash/patina/grading/botanical."
        ),
    },
    "landscape_drift": {
        "period": 22,
        "state_a": "room_interior",
        "state_b": "continental",
        "pattern": "sinusoidal",
        "description": (
            "Room-scale rising to continental view — "
            "the satellite zoom-out from intimate to geographic. "
            "Shared period 22 with catastrophe/heraldic/splash/grading/botanical."
        ),
    },
    "architectural_scan": {
        "period": 24,
        "state_a": "tissue_organ",
        "state_b": "urban_district",
        "pattern": "sinusoidal",
        "description": (
            "Material grain texture rising to urban fabric — "
            "the scale range where texture becomes pattern. "
            "Shared period 24 with patina/grading/botanical."
        ),
    },
    "cosmic_breathing": {
        "period": 30,
        "state_a": "subatomic",
        "state_b": "cosmic",
        "pattern": "sinusoidal",
        "description": (
            "Full Powers of Ten sweep — subatomic to observable universe. "
            "The complete Eames journey in one oscillation cycle. "
            "MAJOR LCM HUB period 30 for full-system synchronization."
        ),
    },
}


# ============================================================================
# Phase 2.7 Attractor Presets
# ============================================================================

SCALE_ATTRACTOR_PRESETS = {
    "period_30": {
        "name": "Period 30 — Universal Sync",
        "description": (
            "Dominant LCM synchronization. Scale state is mid-range "
            "human habitation — the architectural/urban scale where "
            "most aesthetic domains operate by default. The most stable "
            "multi-domain attractor because it's the native scale of "
            "human visual experience and design."
        ),
        "basin_size": 0.116, "classification": "lcm_sync",
        "source_domains": ["microscopy", "diatom", "heraldic", "surface_design", "splash", "patina", "grading", "botanical", "scale"],
        "state": {
            "scale_position": 0.45, "detail_density": 0.65, "observation_intimacy": 0.55,
            "temporal_rate": 0.38, "boundary_sharpness": 0.72,
        },
    },
    "period_29": {
        "name": "Period 29 — Emergent Resonance",
        "description": (
            "Emergent multi-domain attractor. Scale state is tissue-to-object — "
            "the range where microscopy meets the naked eye, where surface "
            "texture becomes visible pattern. The scale of craft and close looking."
        ),
        "basin_size": 0.084, "classification": "lcm_sync",
        "source_domains": ["microscopy", "nuclear", "catastrophe", "diatom", "heraldic"],
        "state": {
            "scale_position": 0.35, "detail_density": 0.75, "observation_intimacy": 0.65,
            "temporal_rate": 0.42, "boundary_sharpness": 0.68,
        },
    },
    "period_19": {
        "name": "Period 19 — Gap Flow",
        "description": (
            "Novel gap-filler. Scale is the molecular-cellular boundary — "
            "where chemistry becomes biology, where self-assembly creates "
            "living structure. The most profound scale transition in nature."
        ),
        "basin_size": 0.074, "classification": "novel",
        "source_domains": ["microscopy", "nuclear", "catastrophe", "diatom"],
        "state": {
            "scale_position": 0.17, "detail_density": 0.80, "observation_intimacy": 0.78,
            "temporal_rate": 0.65, "boundary_sharpness": 0.52,
        },
    },
    "period_28": {
        "name": "Period 28 — Composite Beat",
        "description": (
            "Novel composite beat. Scale state is the building-to-district "
            "transition — where individual architecture dissolves into urban "
            "fabric, where design intent meets emergent city pattern."
        ),
        "basin_size": 0.024, "classification": "novel",
        "source_domains": ["microscopy", "nuclear", "catastrophe", "diatom"],
        "state": {
            "scale_position": 0.56, "detail_density": 0.58, "observation_intimacy": 0.35,
            "temporal_rate": 0.28, "boundary_sharpness": 0.65,
        },
    },
    "period_60": {
        "name": "Period 60 — Harmonic Hub",
        "description": (
            "Major LCM hub. Full scale sweep across multiple orders "
            "of magnitude — every scale domain represented in the long cycle."
        ),
        "basin_size": 0.040, "classification": "harmonic",
        "source_domains": ["microscopy", "nuclear", "catastrophe", "diatom"],
        "state": {
            "scale_position": 0.50, "detail_density": 0.55, "observation_intimacy": 0.45,
            "temporal_rate": 0.35, "boundary_sharpness": 0.50,
        },
    },
    "bifurcation_edge": {
        "name": "Bifurcation Edge — Micro/Macro Threshold",
        "description": (
            "Curated state at the exact boundary between microscopic "
            "and macroscopic — where individual elements become visible "
            "texture, where grain becomes surface. The naked eye limit."
        ),
        "basin_size": None, "classification": "curated",
        "source_domains": ["scale"],
        "state": {
            "scale_position": 0.28, "detail_density": 0.78, "observation_intimacy": 0.68,
            "temporal_rate": 0.48, "boundary_sharpness": 0.62,
        },
    },
    "organic_complexity": {
        "name": "Organic Complexity — Fractal Scale Invariance",
        "description": (
            "Curated state at maximum self-similar complexity — "
            "the fractal sweet spot where patterns repeat across "
            "multiple scale orders. River networks, bronchial trees, "
            "coastlines, galaxy filaments. Scale-invariant beauty."
        ),
        "basin_size": None, "classification": "curated",
        "source_domains": ["scale"],
        "state": {
            "scale_position": 0.50, "detail_density": 0.85, "observation_intimacy": 0.50,
            "temporal_rate": 0.30, "boundary_sharpness": 0.35,
        },
    },
}


# ============================================================================
# Helper Functions
# ============================================================================

def _sc_dist(a: Dict[str, float], b: Dict[str, float]) -> float:
    return math.sqrt(sum((a[p] - b[p]) ** 2 for p in SCALE_PARAMETER_NAMES))

def _sc_nearest_canon(state: Dict[str, float]) -> tuple:
    best, bd = None, float("inf")
    for sid, c in SCALE_CANONICAL_STATES.items():
        d = _sc_dist(state, c)
        if d < bd: best, bd = sid, d
    return best, bd

def _sc_nearest_visual(state: Dict[str, float]) -> tuple:
    best, bd = None, float("inf")
    for vid, vd in SCALE_VISUAL_TYPES.items():
        d = _sc_dist(state, vd["center"])
        if d < bd: best, bd = vid, d
    return best, bd

def _sc_interp(a: Dict[str, float], b: Dict[str, float], t: float, pattern: str = "sinusoidal") -> Dict[str, float]:
    if pattern == "sinusoidal": alpha = 0.5 * (1.0 - math.cos(math.pi * t))
    elif pattern == "triangular": alpha = 2.0 * t if t <= 0.5 else 2.0 * (1.0 - t)
    elif pattern == "square": alpha = 0.0 if t < 0.5 else 1.0
    else: alpha = t
    return {p: a[p] + alpha * (b[p] - a[p]) for p in SCALE_PARAMETER_NAMES}

def _sc_select_vocab(state: Dict[str, float]) -> Dict[str, List[str]]:
    selected = {}
    for cat, terms in SCALE_VISUAL_VOCABULARY.items():
        if cat == "scale_character": idx = round(state["scale_position"] * (len(terms) - 1))
        elif cat == "observation_mode": idx = round(state["scale_position"] * (len(terms) - 1))
        elif cat == "emptiness_density":
            v = state["detail_density"]
            idx = round(v * (len(terms) - 1))
        elif cat == "time_perception":
            idx = round((1.0 - state["temporal_rate"]) * (len(terms) - 1))
        elif cat == "boundary_quality":
            idx = round(state["boundary_sharpness"] * (len(terms) - 1))
        else: idx = 0
        idx = max(0, min(idx, len(terms) - 1))
        nb = [terms[max(0, idx - 1)], terms[idx], terms[min(len(terms) - 1, idx + 1)]]
        selected[cat] = list(dict.fromkeys(nb))
    return selected

def _sc_extract_keywords(text: str) -> Dict[str, List[str]]:
    tl = text.lower()
    matches = {"scales": [], "instruments": [], "phenomena": []}
    scale_pats = {
        "subatomic": ["quark", "quantum", "subatomic", "particle physics"],
        "atomic": ["atom", "atomic", "crystal lattice", "angstrom"],
        "molecular": ["molecule", "protein", "virus", "nano", "dna"],
        "cellular": ["cell", "cellular", "microscope", "bacteria", "diatom"],
        "tissue_organ": ["tissue", "organ", "insect", "leaf", "fingerprint"],
        "human_body": ["human", "body", "person", "portrait", "hand"],
        "room_interior": ["room", "interior", "architecture", "building inside"],
        "building_block": ["building", "street", "city block", "facade"],
        "urban_district": ["neighbourhood", "district", "aerial", "park"],
        "metropolitan": ["city", "metropolitan", "regional", "watershed"],
        "continental": ["continent", "tectonic", "ocean", "mountain range"],
        "planetary": ["planet", "earth", "mars", "orbit", "moon"],
        "stellar": ["star", "solar system", "sun", "comet", "asteroid"],
        "galactic": ["galaxy", "milky way", "nebula", "spiral arm"],
        "cosmic": ["universe", "cosmic", "big bang", "dark energy", "cosmic web"],
    }
    for sc, pats in scale_pats.items():
        for p in pats:
            if p in tl: matches["scales"].append(sc); break
    return matches


# ============================================================================
# LAYER 1 TOOLS
# ============================================================================

@mcp.tool()
def list_scale_orders() -> str:
    """List all 15 scale orders from subatomic to cosmic. Layer 1 (0 tokens)."""
    result = {}
    for sid, sd in SCALE_ORDERS.items():
        result[sid] = {"name": sd["name"], "scale_range": sd["scale_range"],
                       "characteristic_size": sd["characteristic_size"], "si_prefix": sd["si_prefix"]}
    return json.dumps({"scale_orders": result, "total_orders": len(result)}, indent=2)

@mcp.tool()
def get_scale_order_details(scale_id: str) -> str:
    """Get complete specification for a scale order. Layer 1 (0 tokens)."""
    if scale_id not in SCALE_ORDERS:
        return json.dumps({"error": f"Unknown: {scale_id}", "available": list(SCALE_ORDERS.keys())})
    return json.dumps(SCALE_ORDERS[scale_id], indent=2)

@mcp.tool()
def list_observation_instruments() -> str:
    """List observation instruments and their applicable scale ranges. Layer 1 (0 tokens)."""
    return json.dumps({"instruments": OBSERVATION_INSTRUMENTS, "total": len(OBSERVATION_INSTRUMENTS)}, indent=2)

@mcp.tool()
def list_scale_phenomena() -> str:
    """List cross-scale phenomena (fractals, emergence, resolution limits). Layer 1 (0 tokens)."""
    return json.dumps({"phenomena": SCALE_PHENOMENA, "total": len(SCALE_PHENOMENA)}, indent=2)


# ============================================================================
# LAYER 2 TOOLS
# ============================================================================

@mcp.tool()
def classify_scale_intent(user_intent: str) -> str:
    """Classify scale intent from user description. Layer 2 (0 tokens)."""
    matches = _sc_extract_keywords(user_intent)
    primary = matches["scales"][0] if matches["scales"] else "human_body"
    total = sum(len(v) for v in matches.values())
    conf = min(total / 3.0, 1.0)
    sd = SCALE_ORDERS[primary]
    return json.dumps({
        "primary_scale": primary,
        "scale_details": {"name": sd["name"], "scale_range": sd["scale_range"], "characteristic_size": sd["characteristic_size"]},
        "confidence": round(max(conf, 0.3), 2), "matched_keywords": matches,
    }, indent=2)

@mcp.tool()
def map_scale_parameters(
    scale_id: str, intensity: str = "moderate", emphasis: str = "balanced",
) -> str:
    """Map scale order to complete visual parameters. Layer 2 (0 tokens)."""
    if scale_id not in SCALE_ORDERS:
        return json.dumps({"error": f"Unknown: {scale_id}", "available": list(SCALE_ORDERS.keys())})
    sd = SCALE_ORDERS[scale_id]
    state = SCALE_CANONICAL_STATES.get(scale_id, SCALE_CANONICAL_STATES["human_body"])
    vt, vd = _sc_nearest_visual(state)
    vdata = SCALE_VISUAL_TYPES[vt]
    vocab = _sc_select_vocab(state)
    return json.dumps({
        "scale_id": scale_id, "scale_name": sd["name"], "scale_range": sd["scale_range"],
        "intensity": intensity, "emphasis": emphasis, "state": state,
        "nearest_visual_type": vt, "visual_distance": round(vd, 4),
        "phenomena": sd["phenomena"], "color_palette": sd["color_palette"],
        "instruments": sd["instruments"], "visualization_challenge": sd["visualization_challenge"],
        "optical_properties": vdata["optical"], "keywords": vdata["keywords"],
        "color_associations": vdata["color_associations"], "full_vocabulary": vocab,
    }, indent=2)

@mcp.tool()
def enhance_scale_prompt(
    user_intent: str, scale_override: Optional[str] = None, intensity: str = "moderate",
) -> str:
    """Prepare complete scale enhancement for Claude synthesis. Layer 3 interface."""
    classification = json.loads(classify_scale_intent(user_intent))
    scale_id = scale_override or classification["primary_scale"]
    params = json.loads(map_scale_parameters(scale_id=scale_id, intensity=intensity))
    return json.dumps({
        "original_intent": user_intent, "intensity": intensity,
        "classification": classification, "scale_specification": params,
        "synthesis_instructions": {
            "task": "Synthesize image prompt with scale-appropriate visual vocabulary",
            "guidelines": [
                "Use observation_mode appropriate to this scale order",
                "Name the specific instrument or observation method that reveals this scale",
                "Include scale reference object for viewer orientation",
                "Describe boundary_quality appropriate to this scale regime",
                "Apply time_perception — quantum events are instant, geological events are frozen",
                "Reference characteristic phenomena unique to this scale order",
            ],
        },
    }, indent=2)


# ============================================================================
# PHASE 2.6 TOOLS
# ============================================================================

@mcp.tool()
def get_scale_canonical_states() -> str:
    """List all 15 canonical scale states with 5D coordinates. Layer 1 (0 tokens)."""
    result = {}
    for sid, coords in SCALE_CANONICAL_STATES.items():
        vt, vd = _sc_nearest_visual(coords)
        result[sid] = {"coordinates": coords, "nearest_visual_type": vt, "visual_distance": round(vd, 4)}
    return json.dumps({"canonical_states": result, "parameter_names": SCALE_PARAMETER_NAMES,
                       "dimensionality": SCALE_DIMENSIONALITY, "total_states": len(result)}, indent=2)

@mcp.tool()
def get_scale_visual_types() -> str:
    """List all 6 scale visual types with keywords and optical properties. Layer 1 (0 tokens)."""
    result = {}
    for vid, vd in SCALE_VISUAL_TYPES.items():
        result[vid] = {"center": vd["center"], "keywords": vd["keywords"],
                       "optical": vd["optical"], "color_associations": vd["color_associations"]}
    return json.dumps({"visual_types": result, "total_types": len(result),
                       "parameter_names": SCALE_PARAMETER_NAMES}, indent=2)

@mcp.tool()
def list_scale_rhythmic_presets() -> str:
    """List all 5 Phase 2.6 rhythmic presets. Layer 2 (0 tokens)."""
    result = {}
    for n, c in SCALE_RHYTHMIC_PRESETS.items():
        result[n] = {"period": c["period"], "state_a": c["state_a"], "state_b": c["state_b"],
                     "pattern": c["pattern"], "description": c["description"]}
    return json.dumps({"presets": result, "total_presets": len(result),
                       "periods": sorted(set(c["period"] for c in SCALE_RHYTHMIC_PRESETS.values()))}, indent=2)

@mcp.tool()
def apply_scale_rhythmic_preset(preset_name: str) -> str:
    """Apply a curated scale rhythmic preset. Layer 2 (0 tokens)."""
    if preset_name not in SCALE_RHYTHMIC_PRESETS:
        return json.dumps({"error": f"Unknown: {preset_name}", "available": list(SCALE_RHYTHMIC_PRESETS.keys())})
    cfg = SCALE_RHYTHMIC_PRESETS[preset_name]
    sa = SCALE_CANONICAL_STATES[cfg["state_a"]]; sb = SCALE_CANONICAL_STATES[cfg["state_b"]]
    period = cfg["period"]; seq = []
    for step in range(period):
        t = step / period
        state = _sc_interp(sa, sb, t, cfg["pattern"])
        vt, vd = _sc_nearest_visual(state)
        seq.append({"step": step, "phase": round(t, 4),
                     "state": {k: round(v, 4) for k, v in state.items()},
                     "nearest_visual_type": vt, "visual_distance": round(vd, 4)})
    return json.dumps({"preset": preset_name, "period": period, "pattern": cfg["pattern"],
                       "state_a": cfg["state_a"], "state_b": cfg["state_b"],
                       "description": cfg["description"], "sequence": seq, "total_steps": len(seq)}, indent=2)

@mcp.tool()
def generate_scale_rhythmic_sequence(
    state_a_id: str, state_b_id: str, oscillation_pattern: str = "sinusoidal",
    num_cycles: int = 3, steps_per_cycle: int = 20, phase_offset: float = 0.0,
) -> str:
    """Generate custom rhythmic oscillation between any two scale states. Layer 2 (0 tokens)."""
    if state_a_id not in SCALE_CANONICAL_STATES:
        return json.dumps({"error": f"Unknown: {state_a_id}", "available": list(SCALE_CANONICAL_STATES.keys())})
    if state_b_id not in SCALE_CANONICAL_STATES:
        return json.dumps({"error": f"Unknown: {state_b_id}", "available": list(SCALE_CANONICAL_STATES.keys())})
    sa = SCALE_CANONICAL_STATES[state_a_id]; sb = SCALE_CANONICAL_STATES[state_b_id]
    total = num_cycles * steps_per_cycle; seq = []
    for step in range(total):
        t = (step / steps_per_cycle + phase_offset) % 1.0
        state = _sc_interp(sa, sb, t, oscillation_pattern)
        vt, vd = _sc_nearest_visual(state)
        seq.append({"step": step, "cycle": step // steps_per_cycle, "phase": round(t, 4),
                     "state": {k: round(v, 4) for k, v in state.items()},
                     "nearest_visual_type": vt, "visual_distance": round(vd, 4)})
    return json.dumps({"state_a": state_a_id, "state_b": state_b_id, "pattern": oscillation_pattern,
                       "num_cycles": num_cycles, "steps_per_cycle": steps_per_cycle,
                       "phase_offset": phase_offset, "total_steps": total, "sequence": seq}, indent=2)

@mcp.tool()
def compute_scale_distance(id_1: str, id_2: str) -> str:
    """Compute distance between two scale states. Layer 2 (0 tokens)."""
    if id_1 not in SCALE_CANONICAL_STATES:
        return json.dumps({"error": f"Unknown: {id_1}", "available": list(SCALE_CANONICAL_STATES.keys())})
    if id_2 not in SCALE_CANONICAL_STATES:
        return json.dumps({"error": f"Unknown: {id_2}", "available": list(SCALE_CANONICAL_STATES.keys())})
    a = SCALE_CANONICAL_STATES[id_1]; b = SCALE_CANONICAL_STATES[id_2]
    diffs = {p: round(b[p] - a[p], 4) for p in SCALE_PARAMETER_NAMES}
    return json.dumps({"id_1": id_1, "id_2": id_2, "euclidean_distance": round(_sc_dist(a, b), 4),
                       "per_parameter_diff": diffs, "dominant_axis": max(diffs, key=lambda p: abs(diffs[p]))}, indent=2)

@mcp.tool()
def compute_scale_trajectory(start_id: str, end_id: str, num_steps: int = 20) -> str:
    """Compute smooth trajectory between two scale states. Layer 2 (0 tokens)."""
    if start_id not in SCALE_CANONICAL_STATES:
        return json.dumps({"error": f"Unknown: {start_id}", "available": list(SCALE_CANONICAL_STATES.keys())})
    if end_id not in SCALE_CANONICAL_STATES:
        return json.dumps({"error": f"Unknown: {end_id}", "available": list(SCALE_CANONICAL_STATES.keys())})
    a = SCALE_CANONICAL_STATES[start_id]; b = SCALE_CANONICAL_STATES[end_id]
    traj = []
    for i in range(num_steps + 1):
        t = i / num_steps
        state = {p: round(a[p] + t * (b[p] - a[p]), 4) for p in SCALE_PARAMETER_NAMES}
        vt, vd = _sc_nearest_visual(state)
        nc, cd = _sc_nearest_canon(state)
        traj.append({"step": i, "t": round(t, 4), "state": state, "nearest_visual_type": vt,
                      "visual_distance": round(vd, 4), "nearest_canonical": nc, "canonical_distance": round(cd, 4)})
    return json.dumps({"start": start_id, "end": end_id, "total_distance": round(_sc_dist(a, b), 4),
                       "num_steps": num_steps, "trajectory": traj}, indent=2)

@mcp.tool()
def extract_scale_visual_vocabulary(
    state: Optional[Dict[str, float]] = None, scale_id: Optional[str] = None, strength: float = 1.0,
) -> str:
    """Extract visual vocabulary from scale parameter coordinates. Layer 2 (0 tokens)."""
    if state is None and scale_id is None:
        return json.dumps({"error": "Provide either state or scale_id"})
    if scale_id is not None:
        if scale_id not in SCALE_CANONICAL_STATES:
            return json.dumps({"error": f"Unknown: {scale_id}", "available": list(SCALE_CANONICAL_STATES.keys())})
        state = SCALE_CANONICAL_STATES[scale_id]
    for p in SCALE_PARAMETER_NAMES:
        if p not in state:
            return json.dumps({"error": f"Missing: {p}", "required": SCALE_PARAMETER_NAMES})
    vt, vd = _sc_nearest_visual(state)
    vdata = SCALE_VISUAL_TYPES[vt]
    vocab = _sc_select_vocab(state)
    nc, cd = _sc_nearest_canon(state)
    return json.dumps({
        "nearest_visual_type": vt, "distance": round(vd, 4),
        "keywords": vdata["keywords"], "optical_properties": vdata["optical"],
        "color_associations": vdata["color_associations"],
        "nearest_canonical_state": nc, "canonical_distance": round(cd, 4),
        "vocabulary_by_category": vocab, "strength": strength,
        "input_state": {k: round(v, 4) for k, v in state.items()},
    }, indent=2)


# ============================================================================
# PHASE 2.7 TOOLS
# ============================================================================

@mcp.tool()
def list_scale_attractor_presets() -> str:
    """List all 7 attractor presets for scale visualization. Layer 2 (0 tokens)."""
    result = {}
    for aid, ad in SCALE_ATTRACTOR_PRESETS.items():
        vt, vd = _sc_nearest_visual(ad["state"])
        result[aid] = {"name": ad["name"], "description": ad["description"],
                       "basin_size": ad["basin_size"], "classification": ad["classification"],
                       "source_domains": ad["source_domains"], "state": ad["state"],
                       "nearest_visual_type": vt, "visual_distance": round(vd, 4)}
    return json.dumps({"attractor_presets": result, "total_presets": len(result),
                       "parameter_names": SCALE_PARAMETER_NAMES}, indent=2)

@mcp.tool()
def generate_scale_attractor_prompt(
    attractor_id: str = "", custom_state: Optional[Dict[str, float]] = None,
    mode: str = "composite", style_modifier: str = "", keyframe_count: int = 4,
) -> str:
    """Generate image prompt from scale attractor state. Modes: composite, split_view, sequence. Layer 2 (0 tokens)."""
    ameta = None
    if custom_state is not None:
        for p in SCALE_PARAMETER_NAMES:
            if p not in custom_state:
                return json.dumps({"error": f"Missing: {p}", "required": SCALE_PARAMETER_NAMES})
        state = custom_state
    elif attractor_id in SCALE_ATTRACTOR_PRESETS:
        ameta = SCALE_ATTRACTOR_PRESETS[attractor_id]; state = ameta["state"]
    else:
        return json.dumps({"error": "Provide attractor_id or custom_state",
                           "available": list(SCALE_ATTRACTOR_PRESETS.keys())})
    vt, vd = _sc_nearest_visual(state); vdata = SCALE_VISUAL_TYPES[vt]
    vocab = _sc_select_vocab(state); nc, cd = _sc_nearest_canon(state)
    prefix = f"{style_modifier}, " if style_modifier else ""

    if mode == "composite":
        all_kw = list(vdata["keywords"])
        for ct in vocab.values(): all_kw.extend(ct)
        seen = set(); unique = [kw for kw in all_kw if kw not in seen and not seen.add(kw)]
        return json.dumps({
            "mode": "composite", "prompt": prefix + ", ".join(unique),
            "nearest_visual_type": vt, "visual_distance": round(vd, 4), "nearest_canonical_state": nc,
            "optical_properties": vdata["optical"], "color_associations": vdata["color_associations"],
            "attractor": {"id": attractor_id or "custom",
                          "name": ameta["name"] if ameta else "Custom",
                          "basin_size": ameta["basin_size"] if ameta else None,
                          "classification": ameta["classification"] if ameta else "custom"},
            "state": {k: round(v, 4) for k, v in state.items()},
        }, indent=2)
    elif mode == "split_view":
        panels = {cat: {"prompt": prefix + ", ".join(terms), "terms": terms} for cat, terms in vocab.items()}
        return json.dumps({
            "mode": "split_view", "panels": panels, "nearest_visual_type": vt,
            "optical_properties": vdata["optical"], "color_associations": vdata["color_associations"],
            "attractor": {"id": attractor_id or "custom",
                          "name": ameta["name"] if ameta else "Custom",
                          "classification": ameta["classification"] if ameta else "custom"},
            "state": {k: round(v, 4) for k, v in state.items()},
        }, indent=2)
    elif mode == "sequence":
        best_preset, best_diff = None, float("inf")
        target_period = None
        if ameta and ameta.get("basin_size"):
            try: target_period = int(attractor_id.replace("period_", ""))
            except ValueError: pass
        if target_period is None: target_period = 30
        for pn, pc in SCALE_RHYTHMIC_PRESETS.items():
            diff = abs(pc["period"] - target_period)
            if diff < best_diff: best_diff = diff; best_preset = pn
        cfg = SCALE_RHYTHMIC_PRESETS[best_preset]
        sa = SCALE_CANONICAL_STATES[cfg["state_a"]]; sb = SCALE_CANONICAL_STATES[cfg["state_b"]]
        period = cfg["period"]; step_size = max(1, period // keyframe_count)
        keyframes = []
        for ki in range(keyframe_count):
            step = (ki * step_size) % period; t = step / period
            ks = _sc_interp(sa, sb, t, cfg["pattern"])
            kvt, kvd = _sc_nearest_visual(ks); kvdata = SCALE_VISUAL_TYPES[kvt]; kv = _sc_select_vocab(ks)
            all_kw = list(kvdata["keywords"])
            for ct in kv.values(): all_kw.extend(ct)
            seen = set(); unique = [kw for kw in all_kw if kw not in seen and not seen.add(kw)]
            keyframes.append({"keyframe": ki, "step": step, "phase": round(t, 4),
                              "prompt": prefix + ", ".join(unique),
                              "nearest_visual_type": kvt, "visual_distance": round(kvd, 4),
                              "state": {k: round(v, 4) for k, v in ks.items()}})
        return json.dumps({
            "mode": "sequence", "preset_used": best_preset, "preset_period": period,
            "keyframe_count": keyframe_count, "keyframes": keyframes,
            "attractor": {"id": attractor_id or "custom",
                          "name": ameta["name"] if ameta else "Custom",
                          "classification": ameta["classification"] if ameta else "custom"},
        }, indent=2)
    else:
        return json.dumps({"error": f"Unknown mode: {mode}", "available": ["composite", "split_view", "sequence"]})

@mcp.tool()
def generate_scale_sequence_prompts(
    preset_name: str, keyframe_count: int = 4, style_modifier: str = "",
) -> str:
    """Generate keyframe prompts from a Phase 2.6 rhythmic preset. Layer 2 (0 tokens)."""
    if preset_name not in SCALE_RHYTHMIC_PRESETS:
        return json.dumps({"error": f"Unknown: {preset_name}", "available": list(SCALE_RHYTHMIC_PRESETS.keys())})
    cfg = SCALE_RHYTHMIC_PRESETS[preset_name]
    sa = SCALE_CANONICAL_STATES[cfg["state_a"]]; sb = SCALE_CANONICAL_STATES[cfg["state_b"]]
    period = cfg["period"]; step_size = max(1, period // keyframe_count)
    prefix = f"{style_modifier}, " if style_modifier else ""
    keyframes = []
    for ki in range(keyframe_count):
        step = (ki * step_size) % period; t = step / period
        ks = _sc_interp(sa, sb, t, cfg["pattern"])
        kvt, kvd = _sc_nearest_visual(ks); kvdata = SCALE_VISUAL_TYPES[kvt]; kv = _sc_select_vocab(ks)
        all_kw = list(kvdata["keywords"])
        for ct in kv.values(): all_kw.extend(ct)
        seen = set(); unique = [kw for kw in all_kw if kw not in seen and not seen.add(kw)]
        keyframes.append({"keyframe": ki, "step": step, "phase": round(t, 4),
                          "prompt": prefix + ", ".join(unique),
                          "nearest_visual_type": kvt, "visual_distance": round(kvd, 4),
                          "state": {k: round(v, 4) for k, v in ks.items()}})
    return json.dumps({"preset": preset_name, "period": period,
                       "keyframe_count": keyframe_count, "keyframes": keyframes}, indent=2)


# ============================================================================
# DECOMPOSITION ENGINE — Inverse pipeline: text description → 5D coordinates
# Layer 2: deterministic keyword matching, 0 LLM tokens
# ============================================================================

_STOP_WORDS = frozenset({
    'a','an','the','in','on','at','to','of','for','with','by','from','and',
    'or','but','as','is','are','was','were','be','been','being','has','have',
    'had','do','does','did','no','not','all','its','this','that','into','over',
})

def _decompose_extract_fragments(keyword: str) -> List[str]:
    """Sliding window (2-4 words) over keyword phrase."""
    words = keyword.lower().split()
    frags = []
    if len(words) >= 3:
        frags.append(keyword.lower())
    for ws in [4, 3, 2]:
        for i in range(len(words) - ws + 1):
            chunk = words[i:i + ws]
            if any(len(w) > 3 and w not in _STOP_WORDS for w in chunk):
                frags.append(' '.join(chunk))
    return frags

def _decompose_score_type(vtype_data: dict, words: set, full_text: str) -> tuple:
    """Score one visual type against input text. Returns (score, matched_fragments)."""
    score = 0.0
    matched = []
    # Keyword matching
    for kw in vtype_data.get("keywords", []):
        frags = _decompose_extract_fragments(kw)
        best_s, best_f = 0.0, None
        for f in frags:
            if f in full_text:
                if 1.0 > best_s:
                    best_s, best_f = 1.0, f
            else:
                fw = set(f.split()) - _STOP_WORDS
                if fw:
                    ov = len(fw & words) / len(fw)
                    ws = ov * 0.3
                    if ws > best_s:
                        best_s, best_f = ws, f
        if best_f and best_s > 0:
            score += best_s
            matched.append(best_f)
    # Optical property matching
    for pn, pv in vtype_data.get("optical", {}).items():
        pw = set(pv.lower().replace('_', ' ').split())
        po = len(pw & words)
        if po > 0:
            score += 0.5 * (po / len(pw))
            matched.append(f"optical:{pv}")
    # Color association matching
    for color in vtype_data.get("color_associations", []):
        cl = color.lower()
        if cl in full_text:
            score += 0.4
            matched.append(f"color:{color}")
        else:
            cw = set(cl.split()) - _STOP_WORDS
            if cw and len(cw & words) > 0:
                score += 0.2 * (len(cw & words) / len(cw))
    return score, matched

def _decompose_scale(description: str) -> dict:
    """Decompose text description into 5D scale coordinates.

    Algorithm: tokenize → score 6 visual types → softmax blend → 5D coords.
    Layer 2: deterministic, 0 LLM tokens.
    """
    lower = description.lower()
    words = set(re.findall(r'[a-z]+(?:-[a-z]+)*', lower))

    type_scores = {}
    all_matched = {}
    for vid, vd in SCALE_VISUAL_TYPES.items():
        s, m = _decompose_score_type(vd, words, lower)
        type_scores[vid] = s
        all_matched[vid] = m

    max_score = max(type_scores.values()) if type_scores else 0
    # Max possible ≈ 5 keywords × 1.0 + 3 optical × 0.5 + 5 colors × 0.4 = 8.5
    max_possible = 5 * 1.0 + 3 * 0.5 + 5 * 0.4
    confidence = min(1.0, max_score / max_possible) if max_possible > 0 else 0.0

    if confidence < 0.05:
        return {
            "coordinates": {p: 0.5 for p in SCALE_PARAMETER_NAMES},
            "confidence": 0.0, "nearest_type": "", "type_scores": type_scores,
            "type_weights": {}, "matched_fragments": [],
            "optical_match": {}, "color_matches": [],
        }

    # Softmax with temperature 1.5
    t = 1.5
    ms = max(type_scores.values())
    exps = {k: math.exp((v - ms) / t) for k, v in type_scores.items()}
    total = sum(exps.values())
    weights = {k: v / total for k, v in exps.items()}

    # Blend coordinates
    coords = {p: 0.0 for p in SCALE_PARAMETER_NAMES}
    for vid, vd in SCALE_VISUAL_TYPES.items():
        w = weights.get(vid, 0)
        if w > 0:
            for p in SCALE_PARAMETER_NAMES:
                coords[p] += w * vd["center"].get(p, 0)

    nearest = max(type_scores, key=type_scores.get)
    nc = SCALE_VISUAL_TYPES[nearest]["center"]
    ndist = math.sqrt(sum((coords[p] - nc.get(p, 0)) ** 2 for p in SCALE_PARAMETER_NAMES))

    # Collect metadata
    optical_match = {}
    color_matches = []
    frag_list = []
    for vid, mlist in all_matched.items():
        for m in mlist:
            if m.startswith("optical:"):
                oval = m.split(":", 1)[1]
                for pn, pv in SCALE_VISUAL_TYPES[vid].get("optical", {}).items():
                    if pv == oval:
                        optical_match[pn] = oval
            elif m.startswith("color:"):
                color_matches.append(m.split(":", 1)[1])
            else:
                if m not in frag_list:
                    frag_list.append(m)

    return {
        "coordinates": {k: round(v, 4) for k, v in coords.items()},
        "confidence": round(confidence, 4),
        "nearest_type": nearest,
        "nearest_type_distance": round(ndist, 4),
        "type_scores": {k: round(v, 3) for k, v in type_scores.items()},
        "type_weights": {k: round(v, 4) for k, v in weights.items()},
        "matched_fragments": frag_list[:10],
        "optical_match": optical_match,
        "color_matches": color_matches[:8],
    }


@mcp.tool()
def decompose_scale_from_description(description: str) -> str:
    """Decompose text description into 5D scale coordinates. Layer 2 (0 tokens).

    Inverse of the generative pipeline: takes a text description of an image
    or aesthetic artifact and recovers the Powers of Ten parameter coordinates.

    Uses keyword matching against the 6 visual vocabulary types
    (quantum_field, molecular_machinery, living_texture, human_habitation,
    geographic_survey, cosmic_deep) to determine weighted blend coordinates.

    Args:
        description: Image description text (from Claude vision, user text,
                     or any text describing an aesthetic artifact).

    Returns:
        JSON with coordinates (5D), confidence, nearest_type, matched_fragments,
        type_scores, type_weights, optical_match, color_matches.
    """
    result = _decompose_scale(description)
    return json.dumps(result, indent=2)


@mcp.tool()
def validate_scale_decomposition_fidelity() -> str:
    """Self-test: round-trip each visual type's keywords through decomposition. Layer 2 (0 tokens).

    For each of the 6 visual types, uses its own keywords as the description,
    decomposes to coordinates, and compares against the type's known center.
    Reports nearest-type accuracy and mean reconstruction error.
    """
    results = []
    for vid, vd in SCALE_VISUAL_TYPES.items():
        desc = ". ".join(vd["keywords"])
        r = _decompose_scale(desc)
        errs = {p: abs(vd["center"].get(p, 0) - r["coordinates"].get(p, 0))
                for p in SCALE_PARAMETER_NAMES}
        avg_err = sum(errs.values()) / len(errs)
        results.append({
            "type_id": vid, "confidence": r["confidence"],
            "nearest_type": r["nearest_type"],
            "correct": r["nearest_type"] == vid,
            "reconstruction_error": round(avg_err, 4),
            "param_errors": {k: round(v, 4) for k, v in errs.items()},
            "matched_count": len(r["matched_fragments"]),
        })
    correct = sum(1 for r in results if r["correct"])
    avg_e = sum(r["reconstruction_error"] for r in results) / len(results)
    return json.dumps({
        "domain_id": "scale", "total_types": len(results),
        "correct_nearest_count": correct,
        "nearest_accuracy": round(correct / len(results), 3),
        "mean_reconstruction_error": round(avg_e, 4),
        "per_type_results": results,
    }, indent=2)


# ============================================================================
# DOMAIN REGISTRY + SERVER INFO
# ============================================================================

@mcp.tool()
def get_scale_domain_registry_config() -> str:
    """Get domain config for Tier 4D emergent attractor discovery integration."""
    rp = {n: {"name": n, "period": c["period"], "state_a_id": c["state_a"], "state_b_id": c["state_b"],
              "pattern": c["pattern"], "description": c["description"]} for n, c in SCALE_RHYTHMIC_PRESETS.items()}
    rv = {vt: vd["keywords"] for vt, vd in SCALE_VISUAL_TYPES.items()}
    return json.dumps({
        "domain_id": "scale", "display_name": "Powers of Ten / Scale Orders",
        "description": "Physical scale aesthetic composition from subatomic to cosmic",
        "mcp_server": "powers-of-ten-mcp",
        "parameter_names": SCALE_PARAMETER_NAMES,
        "state_coordinates": SCALE_CANONICAL_STATES,
        "presets": rp, "vocabulary": rv,
        "periods": sorted(set(c["period"] for c in SCALE_RHYTHMIC_PRESETS.values())),
        "attractor_presets": {aid: {"name": ad["name"], "basin_size": ad["basin_size"],
                                     "classification": ad["classification"], "state": ad["state"]}
                              for aid, ad in SCALE_ATTRACTOR_PRESETS.items()},
        "domain_registry_ready": True,
    }, indent=2)

@mcp.tool()
def get_server_info() -> str:
    """Get information about the Powers of Ten MCP server."""
    return json.dumps({
        "name": "Powers of Ten / Scale Orders MCP",
        "version": "1.1.0-phase2.7+tier4d+decompose",
        "architecture": "three_layer_olog",
        "description": (
            "Physical scale composition from 10⁻¹⁸ to 10²⁶ metres. "
            "Every other aesthetic domain operates at some scale — "
            "this server provides the scale axis that contextualizes all of them. "
            "Inspired by Charles and Ray Eames' Powers of Ten (1977)."
        ),
        "domain_coverage": {
            "scale_orders": len(SCALE_ORDERS), "observation_instruments": len(OBSERVATION_INSTRUMENTS),
            "scale_phenomena": len(SCALE_PHENOMENA), "canonical_states": len(SCALE_CANONICAL_STATES),
            "visual_types": len(SCALE_VISUAL_TYPES), "parameter_dimensions": SCALE_DIMENSIONALITY,
        },
        "phase_2_6": {
            "presets": list(SCALE_RHYTHMIC_PRESETS.keys()),
            "periods": sorted(set(c["period"] for c in SCALE_RHYTHMIC_PRESETS.values())),
        },
        "phase_2_7": {
            "attractors": list(SCALE_ATTRACTOR_PRESETS.keys()),
            "prompt_modes": ["composite", "split_view", "sequence"],
        },
        "decomposition": {
            "tools": ["decompose_scale_from_description", "validate_scale_decomposition_fidelity"],
            "algorithm": "keyword_matching_softmax_blend",
            "visual_types_used": len(SCALE_VISUAL_TYPES),
            "cost": "0 tokens (Layer 2 deterministic)",
        },
        "scale_range": "10⁻¹⁸ m (subatomic) to 10²⁶ m (observable universe)",
        "cost_model": "0 tokens Layers 1-2, creative synthesis at Layer 3",
    }, indent=2)


if __name__ == "__main__":
    mcp.run()

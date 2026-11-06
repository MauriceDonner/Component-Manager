"""
Configuration module

Contains all configuration data, such as static IPs or configuration parameters that are not usually changed
"""

NETWORK = {
    "SEMDEX": {
        "Robot":         "192.168.0.1",
        "Lineartrack":   "192.168.0.3",
        "Loadport_1":    "192.168.0.21",
        "Loadport_2":    "192.168.0.22",
        "Loadport_3":    "192.168.0.23",
        "Prealigner":    "192.168.0.151",
    },
    "WMC": {
        "Robot":         "192.168.30.20",
        "Lineartrack":   "192.168.30.21",
        "WID_Reader":    "192.168.30.61",
        "WID_Reader 2":  "192.168.30.62",
        "WID_Reader 3":  "192.168.30.63",
        "Prealigner":    "192.168.30.70",
        "Loadport_1":    "192.168.30.110",
        "Loadport_2":    "192.168.30.120",
        "Loadport_3":    "192.168.30.130",
        "CID_Reader_1":  "192.168.30.111",
        "CID_Reader_2":  "192.168.30.112",
        "CID_Reader_3":  "192.168.30.113",
    },
}

LOADPORTS = ["RV201-F07-000"]
ROBOTS = ["RR754"]
PREALIGNERS = ["RA320_002", "RA320_003", "RA420_001"]
OTHER = ["RTS13"]

OTHER_IPS = {
    "172.20.9.100":  "Loadport_1",
    "172.20.9.101":  "Loadport_1",
    "172.20.9.102":  "Loadport_2",
    "172.20.9.103":  "Loadport_3",
    "172.20.9.140":  "Lineartrack",
    "172.20.9.150":  "Robot",
    "172.20.9.151":  "Robot",
    "172.20.9.160":  "Prealigner",
    "172.20.9.161":  "Prealigner",
    "172.20.9.220":  "Teaching Pendant",
    "192.168.0.2":   "SEMDEX Teaching Pendant",
    "192.168.0.161": "SEMDEX WID reader",
    "192.168.30.1":  "WMC Software PC",
    "192.168.40.2":  "WMC Hardware PC",
    "192.168.60.55": "Reolink Camera (?)",
    "192.168.60.56": "Reolink Camera (?)",
    "192.168.60.57": "Reolink Camera (?)",
    "192.168.60.58": "Reolink Camera (?)",
    "192.168.60.59": "Reolink Camera (?)",
}

CANCEL_CODES = {
    "0001": "Command not designated",
    "0002": "The designated target motion not equipped",
    "0003": "Too many/too few parameters (number of elements)",
    "0004": "Command not equipped",
    "0005": "Too many/too few parameters",
    "0006": "Abnormal range of the parameter",
    "0007": "Abnormal mode",
    "0008": "Abnormal data",
    "0009": "System in preparation",
    "000A": "Origin search not completed",
    "000B": "Moving/Processing",
    "000C": "No motion",
    "000D": "Abnormal flash memory",
    "000E": "Insufficient memory",
    "000F": "Error-occurred state",
    "0010": "Origin search is completed but the motion cannot be started due to interlock",
    "0011": "The emergency stop signal is turned on.",
    "0012": "The temporarily stop signal is turned on.",
    "0013": "Abnormal interlock signal",
    "0014": "Drive power is turned off.",
    "0015": "Not excited",
    "0016": "Abnormal current position",
    "0017": "Abnormal target position",
    "0018": "Command processing",
    "0019": "Invalid work state"
}

LP_INPUT_SIGNAL = {
    "0":  "Emergency stop (External input)",
    "1":  "Pause (External input)",
    "2":  "",
    "3":  "",
    "4":  "Exhaust FAN1",
    "5":  "Exhaust FAN2",
    "6":  "Protrusion",
    "7":  "Protrusion 2",
    "8":  "FOUP door left close",
    "9":  "FOUP door left open",
    "10": "FOUP door right close",
    "11": "FOUP door right open",
    "12": "Mapping sensor containing",
    "13": "Mapping sensor preparation",
    "14": "Upper pressure limit",
    "15": "Lower pressure limit",
    "16": "Carrier clamp open",
    "17": "Carrier clamp close",
    "18": "Presence left",
    "19": "Presence right",
    "20": "Presence middle",
    "21": "Info pad A (Option)",
    "22": "Info pad B (Option)",
    "23": "Info pad C (Option)",
    "24": "Info pad D",
    "25": "Presence",
    "26": "FOSB identification sensor (Option)",
    "27": "Obstacle detecting sensor",
    "28": "Door detection",
    "29": "",
    "30": "Open carrier detecting sensor (Option)",
    "31": "",
    "32": "Stage rotation: Backward",
    "33": "Stage rotation: Forward",
    "34": "BCR lifting",
    "35": "BCR lowering",
    "36": "Cover lock",
    "37": "Cover unlock",
    "38": "Carrier retainer: Lowering",
    "39": "Carrier retainer: Lifting",
    "40": "External SW1 (ACCESS/LOAD)",
    "41": "External SW2 (Option)",
    "42": "External SW3 (UNLOAD) (Option)",
    "43": "",
    "44": "",
    "45": "",
    "46": "PFA L (Option)",
    "47": "PFA R (Option)",
    "48": "300 mm DSC",
    "49": "200 mm DSC",
    "50": "150 mm DSC",
    "51": "Common",
    "52": "200 mm",
    "53": "150 mm",
    "54": "Adapter",
    "55": "Cover",
    "56": "VALID (E84)",
    "57": "CS_0 (E84)",
    "58": "CS_1 (E84)",
    "59": "",
    "60": "TR_REQ (E84)",
    "61": "BUSY (E84)",
    "62": "COMPT (E84)",
    "63": "CONT (E84)",
}

LP_OUTPUT_SIGNAL = {
    "0":  "Preparation completed",
    "1":  "Pause",
    "2":  "Significant error",
    "3":  "Light error",
    "4":  "Protrusion 2 enabled",
    "5":  "Adapter clamp",
    "6":  "Adapter power",
    "7":  "Obstacle detection cancel",
    "8":  "",
    "9":  "",
    "10": "Carrier clamp close",
    "11": "Carrier clamp open",
    "12": "FOUP door lock open",
    "13": "FOUP door lock close",
    "14": "",
    "15": "",
    "16": "Mapping sensor preparation",
    "17": "Mapping sensor containing",
    "18": "Chuckling on",
    "19": "Chuckling off",
    "20": "Cover lock",
    "21": "Cover unlock",
    "22": "",
    "23": "",
    "24": "Door open (External output)",
    "25": "Carrier clamp (External output)",
    "26": "Carrier presence sensor on (External output)",
    "27": "Preparation completed (External output)",
    "28": "Carrier properly placed (External output)",
    "29": "",
    "30": "",
    "31": "",
    "32": "Stage rotation: Backward",
    "33": "Stage rotation: Forward",
    "34": "BCR lifting",
    "35": "BCR lowering",
    "36": "",
    "37": "",
    "38": "Carrier retainer: Lowering",
    "39": "Carrier retainer: Lifting",
    "40": "External SW1LED (ACCESS/LOAD)",
    "41": "External SW3LED (UNLOAD) (Option)",
    "42": "LOAD LED",
    "43": "UNLOAD LED",
    "44": "PRESENCE LED",
    "45": "PLACEMENT LED",
    "46": "MANUAL LED",
    "47": "ERROR LED",
    "48": "CLAMP LED",
    "49": "DOCK LED",
    "50": "BUSY LED",
    "51": "AUTO LED",
    "52": "RESERVED LED",
    "53": "CLOSE LED",
    "54": "LOCK LED",
    "55": "",
    "56": "L_REQ (E84)",
    "57": "U_REQ (E84)",
    "58": "",
    "59": "READY (E84)",
    "60": "",
    "61": "",
    "62": "HO-AVBL (E84)",
    "63": "ES (E84)",
}

# Add individual component settings here
CONFIG_MENU_OPTIONS = {
    'Common': [
        {'label': 'Configure Component', 'type': 'checkbox', 'key': 'Configure', 'enabled': False},
        {'label': 'Change IP', 'type': 'value', 'key': 'Target_IP', 'value': None, 'enabled': False},
        {'label': 'Basic settings', 'type': 'checkbox', 'key': 'Basic_Settings', 'enabled': True}
    ],
    'RA320_002': [
        { 'label': 'Slow mode (ext. notch)', 'type': 'checkbox', 'key': 'Slow_Mode', 'enabled': False},
        { 'label': 'Notch angle', 'type': 'value', 'key': 'Notch_Angle', 'value': None, 'enabled': True}
    ],
    'RA320_003': [
        { 'label': 'Spindle tolerance fix', 'type': 'checkbox', 'key': 'Spindle_Fix', 'enabled': True},
        { 'label': 'Slow mode (ext. notch)', 'type': 'checkbox', 'key': 'Slow_Mode', 'enabled': False},
        { 'label': 'Notch angle', 'type': 'value', 'key': 'Notch_Angle', 'value': None, 'enabled': False},
        { 'label': 'Spindle angle', 'type': 'value', 'key': 'Spindle_Angle', 'value': None, 'enabled': False}
    ],
    'RR754': [
        { 'label': 'No interpolation', 'type': 'checkbox', 'key': 'No_Interpolation', 'enabled': True},
        { 'label': 'Flip near', 'type': 'checkbox', 'key': 'Flip_Near', 'enabled': True},
    ],
    'RA420_001': [
        { 'label': 'Slow mode (ext. notch)', 'type': 'checkbox', 'key': 'Slow_Mode', 'enabled': False},
        { 'label': 'Notch angle', 'type': 'value', 'key': 'Notch_Angle', 'value': None, 'enabled': False}
    ],
    'RTS13': [],
    'RV201-F07-000': [
        { 'label': 'Set Body Number', 'type': 'sub_selection', 'options': [1,2,3,'Do not set'], 'key': 'Set_Body_Number', 'value': None, 'initial': None, 'enabled': False }
    ]
}

COMPONENT_MENU_OPTIONS = {
    'Common': [
        {'label': 'Get Status', 'type': 'command', 'action': 'get_status'},
        {'label': 'Change IP', 'type': 'value', 'action': 'change_IP', 'action_factory': 'change_IP_popup'},
        {'label': 'Set Log Host IP', 'type': 'value', 'action': 'set_log_host', 'action_factory': 'change_log_host_popup'},
        {'label': 'Create backup (Read Data)', 'type': 'command', 'action': 'read_data'}
    ],
    'RR754': [
        {'label': 'Read External Sensors (GAIO)', 'type': 'command', 'action': 'GAIO'},
        {'label': 'Adjust wafer centering', 'type': 'menu', 'action': 'update_center', 'action_factory': 'update_center_popup'},
        # {'label': 'Set Automatic Status Reports ON (SAIO)', 'type': 'command', 'action': 'SAIO_on'},
        # {'label': 'Set Automatic Status Reports OFF (SAIO)', 'type': 'command', 'action': 'SAIO_off'},
        # {'label': 'Set upper arm laser', 'type': 'selection', 'action': 'set_laser', 'action_factory': 'upper_laser_popup'},
        # {'label': 'Set lower arm laser', 'type': 'selection', 'action': 'set_laser', 'action_factory': 'lower_laser_popup'},
        # {'label': 'No Interpolation', 'type': 'command', 'action': 'no_interpolation'},
        # {'label': 'Set Flip near', 'type': 'command', 'action': 'set_flip_near', 'action_factory': 'set_flip_near_popup'}
    ],
    'RV201-F07-000': [
        {'label': 'Get Rotary Switch Position', 'type': 'command', 'action': 'get_rotary_switch_value'}
    ]
}

class MESSAGES:
    SUCCESS = "Program ran successfully"
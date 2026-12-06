"""مولّد تلقائياً — مكتبة ogb لـ APL.

مكتبة ogb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ogb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OGB_FUNCS = {
    "وجب_جرافبروبريد_داتاسيت_بيج_بيج_جراف_بروب_بريد_داتاسيت": "ogb.graphproppred.dataset_pyg.PygGraphPropPredDataset",
    "وجب_جرافبروبريد_داتاسيت_بيج_بيج_جراف_بروب_بريد_داتاسيت_بروسيس": "ogb.graphproppred.dataset_pyg.PygGraphPropPredDataset.process",
    "وجب_جرافبروبريد_داتاسيت_بيج_بيج_جراف_بروب_بريد_داتاسيت_جلب_يدكس_قسّم": "ogb.graphproppred.dataset_pyg.PygGraphPropPredDataset.get_idx_split",
    "وجب_جرافبروبريد_داتاسيت_بيج_بيج_جراف_بروب_بريد_داتاسيت_دونلود": "ogb.graphproppred.dataset_pyg.PygGraphPropPredDataset.download",
    "وجب_جرافبروبريد_داتاسيت_جراف_بروب_بريد_داتاسيت": "ogb.graphproppred.dataset.GraphPropPredDataset",
    "وجب_جرافبروبريد_داتاسيت_جراف_بروب_بريد_داتاسيت_بر_بروسيس": "ogb.graphproppred.dataset.GraphPropPredDataset.pre_process",
    "وجب_جرافبروبريد_داتاسيت_جراف_بروب_بريد_داتاسيت_جلب_يدكس_قسّم": "ogb.graphproppred.dataset.GraphPropPredDataset.get_idx_split",
    "وجب_جرافبروبريد_مول_ينكودير_اتوم_ينكودير": "ogb.graphproppred.mol_encoder.AtomEncoder",
    "وجب_جرافبروبريد_مول_ينكودير_اتوم_ينكودير_فوروارد": "ogb.graphproppred.mol_encoder.AtomEncoder.forward",
    "وجب_جرافبروبريد_مول_ينكودير_بوند_ينكودير": "ogb.graphproppred.mol_encoder.BondEncoder",
    "وجب_جرافبروبريد_مول_ينكودير_بوند_ينكودير_فوروارد": "ogb.graphproppred.mol_encoder.BondEncoder.forward",
    "وجب_جرافبروبريد_يفالوات_يفالواتور": "ogb.graphproppred.evaluate.Evaluator",
    "وجب_جرافبروبريد_يفالوات_يفالواتور_يفال": "ogb.graphproppred.evaluate.Evaluator.eval",
    "وجب_فيرسيون_تشيك": "ogb.version.check",
    "وجب_لسك_بكقم_4_م_PCQM_4_M_داتاسيت": "ogb.lsc.pcqm4m.PCQM4MDataset",
    "وجب_لسك_بكقم_4_م_PCQM_4_M_داتاسيت_بريبار_جراف": "ogb.lsc.pcqm4m.PCQM4MDataset.prepare_graph",
    "وجب_لسك_بكقم_4_م_PCQM_4_M_داتاسيت_بريبار_سميليس": "ogb.lsc.pcqm4m.PCQM4MDataset.prepare_smiles",
    "وجب_لسك_بكقم_4_م_PCQM_4_M_داتاسيت_جلب_يدكس_قسّم": "ogb.lsc.pcqm4m.PCQM4MDataset.get_idx_split",
    "وجب_لسك_بكقم_4_م_PCQM_4_M_داتاسيت_دونلود": "ogb.lsc.pcqm4m.PCQM4MDataset.download",
    "وجب_لسك_بكقم_4_م_PCQM_4_M_يفالواتور": "ogb.lsc.pcqm4m.PCQM4MEvaluator",
    "وجب_لسك_بكقم_4_م_PCQM_4_M_يفالواتور_ساف_تيست_سوبميسيون": "ogb.lsc.pcqm4m.PCQM4MEvaluator.save_test_submission",
    "وجب_لسك_بكقم_4_م_PCQM_4_M_يفالواتور_يفال": "ogb.lsc.pcqm4m.PCQM4MEvaluator.eval",
    "وجب_لسك_بكقم_4_م_بيج_بيج_PCQM_4_M_داتاسيت": "ogb.lsc.pcqm4m_pyg.PygPCQM4MDataset",
    "وجب_لسك_بكقم_4_م_بيج_بيج_PCQM_4_M_داتاسيت_بروسيس": "ogb.lsc.pcqm4m_pyg.PygPCQM4MDataset.process",
    "وجب_لسك_بكقم_4_م_بيج_بيج_PCQM_4_M_داتاسيت_جلب_يدكس_قسّم": "ogb.lsc.pcqm4m_pyg.PygPCQM4MDataset.get_idx_split",
    "وجب_لسك_بكقم_4_م_بيج_بيج_PCQM_4_M_داتاسيت_دونلود": "ogb.lsc.pcqm4m_pyg.PygPCQM4MDataset.download",
    "وجب_لسك_بكقم_4_مف_2_PCQM_4_مف_2_داتاسيت": "ogb.lsc.pcqm4mv2.PCQM4Mv2Dataset",
    "وجب_لسك_بكقم_4_مف_2_PCQM_4_مف_2_داتاسيت_بريبار_جراف": "ogb.lsc.pcqm4mv2.PCQM4Mv2Dataset.prepare_graph",
    "وجب_لسك_بكقم_4_مف_2_PCQM_4_مف_2_داتاسيت_بريبار_سميليس": "ogb.lsc.pcqm4mv2.PCQM4Mv2Dataset.prepare_smiles",
    "وجب_لسك_بكقم_4_مف_2_PCQM_4_مف_2_داتاسيت_جلب_يدكس_قسّم": "ogb.lsc.pcqm4mv2.PCQM4Mv2Dataset.get_idx_split",
    "وجب_لسك_بكقم_4_مف_2_PCQM_4_مف_2_داتاسيت_دونلود": "ogb.lsc.pcqm4mv2.PCQM4Mv2Dataset.download",
    "وجب_لسك_بكقم_4_مف_2_PCQM_4_مف_2_يفالواتور": "ogb.lsc.pcqm4mv2.PCQM4Mv2Evaluator",
    "وجب_لسك_بكقم_4_مف_2_PCQM_4_مف_2_يفالواتور_ساف_تيست_سوبميسيون": "ogb.lsc.pcqm4mv2.PCQM4Mv2Evaluator.save_test_submission",
    "وجب_لسك_بكقم_4_مف_2_PCQM_4_مف_2_يفالواتور_يفال": "ogb.lsc.pcqm4mv2.PCQM4Mv2Evaluator.eval",
    "وجب_لسك_بكقم_4_مف_2_بيج_بيج_PCQM_4_مف_2_داتاسيت": "ogb.lsc.pcqm4mv2_pyg.PygPCQM4Mv2Dataset",
    "وجب_لسك_بكقم_4_مف_2_بيج_بيج_PCQM_4_مف_2_داتاسيت_بروسيس": "ogb.lsc.pcqm4mv2_pyg.PygPCQM4Mv2Dataset.process",
    "وجب_لسك_بكقم_4_مف_2_بيج_بيج_PCQM_4_مف_2_داتاسيت_جلب_يدكس_قسّم": "ogb.lsc.pcqm4mv2_pyg.PygPCQM4Mv2Dataset.get_idx_split",
    "وجب_لسك_بكقم_4_مف_2_بيج_بيج_PCQM_4_مف_2_داتاسيت_دونلود": "ogb.lsc.pcqm4mv2_pyg.PygPCQM4Mv2Dataset.download",
    "وجب_لسك_ماج_240_م_MAG_240_M_داتاسيت": "ogb.lsc.mag240m.MAG240MDataset",
    "وجب_لسك_ماج_240_م_MAG_240_M_داتاسيت_جلب_يدكس_قسّم": "ogb.lsc.mag240m.MAG240MDataset.get_idx_split",
    "وجب_لسك_ماج_240_م_MAG_240_M_داتاسيت_دونلود": "ogb.lsc.mag240m.MAG240MDataset.download",
    "وجب_لسك_ماج_240_م_MAG_240_M_داتاسيت_يدج_فهرس": "ogb.lsc.mag240m.MAG240MDataset.edge_index",
    "وجب_لسك_ماج_240_م_MAG_240_M_يفالواتور": "ogb.lsc.mag240m.MAG240MEvaluator",
    "وجب_لسك_ماج_240_م_MAG_240_M_يفالواتور_ساف_تيست_سوبميسيون": "ogb.lsc.mag240m.MAG240MEvaluator.save_test_submission",
    "وجب_لسك_ماج_240_م_MAG_240_M_يفالواتور_يفال": "ogb.lsc.mag240m.MAG240MEvaluator.eval",
    "وجب_لسك_وتيلس_قسّم_تيست": "ogb.lsc.utils.split_test",
    "وجب_لسك_ويكيكج_90_م_ويكي_KG_90_M_داتاسيت": "ogb.lsc.wikikg90m.WikiKG90MDataset",
    "وجب_لسك_ويكيكج_90_م_ويكي_KG_90_M_داتاسيت_دونلود": "ogb.lsc.wikikg90m.WikiKG90MDataset.download",
    "وجب_لسك_ويكيكج_90_م_ويكي_KG_90_M_يفالواتور": "ogb.lsc.wikikg90m.WikiKG90MEvaluator",
    "وجب_لسك_ويكيكج_90_م_ويكي_KG_90_M_يفالواتور_ساف_تيست_سوبميسيون": "ogb.lsc.wikikg90m.WikiKG90MEvaluator.save_test_submission",
    "وجب_لسك_ويكيكج_90_م_ويكي_KG_90_M_يفالواتور_يفال": "ogb.lsc.wikikg90m.WikiKG90MEvaluator.eval",
    "وجب_لسك_ويكيكج_90_مف_2_ويكي_KG_90_مف_2_داتاسيت": "ogb.lsc.wikikg90mv2.WikiKG90Mv2Dataset",
    "وجب_لسك_ويكيكج_90_مف_2_ويكي_KG_90_مف_2_داتاسيت_تيست_قاموس": "ogb.lsc.wikikg90mv2.WikiKG90Mv2Dataset.test_dict",
    "وجب_لسك_ويكيكج_90_مف_2_ويكي_KG_90_مف_2_داتاسيت_دونلود": "ogb.lsc.wikikg90mv2.WikiKG90Mv2Dataset.download",
    "وجب_لسك_ويكيكج_90_مف_2_ويكي_KG_90_مف_2_يفالواتور": "ogb.lsc.wikikg90mv2.WikiKG90Mv2Evaluator",
    "وجب_لسك_ويكيكج_90_مف_2_ويكي_KG_90_مف_2_يفالواتور_ساف_تيست_سوبميسيون": "ogb.lsc.wikikg90mv2.WikiKG90Mv2Evaluator.save_test_submission",
    "وجب_لسك_ويكيكج_90_مف_2_ويكي_KG_90_مف_2_يفالواتور_يفال": "ogb.lsc.wikikg90mv2.WikiKG90Mv2Evaluator.eval",
    "وجب_لينكبروبريد_داتاسيت_بيج_بيج_لينك_بروب_بريد_داتاسيت": "ogb.linkproppred.dataset_pyg.PygLinkPropPredDataset",
    "وجب_لينكبروبريد_داتاسيت_بيج_بيج_لينك_بروب_بريد_داتاسيت_بروسيس": "ogb.linkproppred.dataset_pyg.PygLinkPropPredDataset.process",
    "وجب_لينكبروبريد_داتاسيت_بيج_بيج_لينك_بروب_بريد_داتاسيت_جلب_يدج_قسّم": "ogb.linkproppred.dataset_pyg.PygLinkPropPredDataset.get_edge_split",
    "وجب_لينكبروبريد_داتاسيت_بيج_بيج_لينك_بروب_بريد_داتاسيت_دونلود": "ogb.linkproppred.dataset_pyg.PygLinkPropPredDataset.download",
    "وجب_لينكبروبريد_داتاسيت_لينك_بروب_بريد_داتاسيت": "ogb.linkproppred.dataset.LinkPropPredDataset",
    "وجب_لينكبروبريد_داتاسيت_لينك_بروب_بريد_داتاسيت_بر_بروسيس": "ogb.linkproppred.dataset.LinkPropPredDataset.pre_process",
    "وجب_لينكبروبريد_داتاسيت_لينك_بروب_بريد_داتاسيت_جلب_يدج_قسّم": "ogb.linkproppred.dataset.LinkPropPredDataset.get_edge_split",
    "وجب_لينكبروبريد_يفالوات_يفالواتور": "ogb.linkproppred.evaluate.Evaluator",
    "وجب_لينكبروبريد_يفالوات_يفالواتور_يفال": "ogb.linkproppred.evaluate.Evaluator.eval",
    "وجب_نوديبروبريد_داتاسيت_بيج_بيج_نود_بروب_بريد_داتاسيت": "ogb.nodeproppred.dataset_pyg.PygNodePropPredDataset",
    "وجب_نوديبروبريد_داتاسيت_بيج_بيج_نود_بروب_بريد_داتاسيت_بروسيس": "ogb.nodeproppred.dataset_pyg.PygNodePropPredDataset.process",
    "وجب_نوديبروبريد_داتاسيت_بيج_بيج_نود_بروب_بريد_داتاسيت_جلب_يدكس_قسّم": "ogb.nodeproppred.dataset_pyg.PygNodePropPredDataset.get_idx_split",
    "وجب_نوديبروبريد_داتاسيت_بيج_بيج_نود_بروب_بريد_داتاسيت_دونلود": "ogb.nodeproppred.dataset_pyg.PygNodePropPredDataset.download",
    "وجب_نوديبروبريد_داتاسيت_نود_بروب_بريد_داتاسيت": "ogb.nodeproppred.dataset.NodePropPredDataset",
    "وجب_نوديبروبريد_داتاسيت_نود_بروب_بريد_داتاسيت_بر_بروسيس": "ogb.nodeproppred.dataset.NodePropPredDataset.pre_process",
    "وجب_نوديبروبريد_داتاسيت_نود_بروب_بريد_داتاسيت_جلب_يدكس_قسّم": "ogb.nodeproppred.dataset.NodePropPredDataset.get_idx_split",
    "وجب_نوديبروبريد_يفالوات_يفالواتور": "ogb.nodeproppred.evaluate.Evaluator",
    "وجب_نوديبروبريد_يفالوات_يفالواتور_يفال": "ogb.nodeproppred.evaluate.Evaluator.eval",
    "وجب_وتيلس_تورتش_وتيل_ريبلاك_نومبي_ويث_تورتشتينسور": "ogb.utils.torch_util.replace_numpy_with_torchtensor",
    "وجب_وتيلس_تورتش_وتيل_كل_نومبي": "ogb.utils.torch_util.all_numpy",
    "وجب_وتيلس_فيتوريس_اتوم_إلى_فيتور_فيكتور": "ogb.utils.features.atom_to_feature_vector",
    "وجب_وتيلس_فيتوريس_اتوم_فيتور_فيكتور_إلى_قاموس": "ogb.utils.features.atom_feature_vector_to_dict",
    "وجب_وتيلس_فيتوريس_بوند_إلى_فيتور_فيكتور": "ogb.utils.features.bond_to_feature_vector",
    "وجب_وتيلس_فيتوريس_بوند_فيتور_فيكتور_إلى_قاموس": "ogb.utils.features.bond_feature_vector_to_dict",
    "وجب_وتيلس_فيتوريس_جلب_اتوم_فيتور_ديمس": "ogb.utils.features.get_atom_feature_dims",
    "وجب_وتيلس_فيتوريس_جلب_بوند_فيتور_ديمس": "ogb.utils.features.get_bond_feature_dims",
    "وجب_وتيلس_فيتوريس_ساف_فهرس": "ogb.utils.features.safe_index",
    "وجب_وتيلس_مول_سميليس_2_جراف": "ogb.utils.mol.smiles2graph",
    "وجب_وتيلس_ورل_دونلود_ورل": "ogb.utils.url.download_url",
    "وجب_وتيلس_ورل_ديسيد_دونلود": "ogb.utils.url.decide_download",
    "وجب_وتيلس_ورل_ماكيديرس": "ogb.utils.url.makedirs",
    "وجب_وتيلس_ورل_ميب_سجل": "ogb.utils.url.maybe_log",
    "وجب_وتيلس_ورل_يكستراكت_اضمم": "ogb.utils.url.extract_zip",
    "وجب_يو_اقرأ_جراف_بيج_اقرأ_جراف_بيج": "ogb.io.read_graph_pyg.read_graph_pyg",
    "وجب_يو_اقرأ_جراف_بيج_اقرأ_هيتيروجراف_بيج": "ogb.io.read_graph_pyg.read_heterograph_pyg",
    "وجب_يو_اقرأ_جراف_راو_اقرأ_بيناري_جراف_راو": "ogb.io.read_graph_raw.read_binary_graph_raw",
    "وجب_يو_اقرأ_جراف_راو_اقرأ_بيناري_هيتيروجراف_راو": "ogb.io.read_graph_raw.read_binary_heterograph_raw",
    "وجب_يو_اقرأ_جراف_راو_اقرأ_كسف_جراف_راو": "ogb.io.read_graph_raw.read_csv_graph_raw",
    "وجب_يو_اقرأ_جراف_راو_اقرأ_كسف_هيتيروجراف_راو": "ogb.io.read_graph_raw.read_csv_heterograph_raw",
    "وجب_يو_اقرأ_جراف_راو_اقرأ_نبز_قاموس": "ogb.io.read_graph_raw.read_npz_dict",
    "وجب_يو_اقرأ_جراف_راو_اقرأ_نود_لابيل_هيتيرو": "ogb.io.read_graph_raw.read_node_label_hetero",
    "وجب_يو_اقرأ_جراف_راو_اقرأ_نوديسبليتيدكس_قسّم_هيتيرو": "ogb.io.read_graph_raw.read_nodesplitidx_split_hetero",
    "وجب_يو_ساف_داتاسيت_تيست_داتاسيتسافير": "ogb.io.save_dataset.test_datasetsaver",
    "وجب_يو_ساف_داتاسيت_داتاسيت_سافير": "ogb.io.save_dataset.DatasetSaver",
    "وجب_يو_ساف_داتاسيت_داتاسيت_سافير_اضمم": "ogb.io.save_dataset.DatasetSaver.zip",
    "وجب_يو_ساف_داتاسيت_داتاسيت_سافير_انسخ_مابينج_دير": "ogb.io.save_dataset.DatasetSaver.copy_mapping_dir",
    "وجب_يو_ساف_داتاسيت_داتاسيت_سافير_جلب_ميتا_قاموس": "ogb.io.save_dataset.DatasetSaver.get_meta_dict",
    "وجب_يو_ساف_داتاسيت_داتاسيت_سافير_ساف_تارجيت_لابيلس": "ogb.io.save_dataset.DatasetSaver.save_target_labels",
    "وجب_يو_ساف_داتاسيت_داتاسيت_سافير_ساف_تاسك_معلومات": "ogb.io.save_dataset.DatasetSaver.save_task_info",
    "وجب_يو_ساف_داتاسيت_داتاسيت_سافير_ساف_جراف_قائمة": "ogb.io.save_dataset.DatasetSaver.save_graph_list",
    "وجب_يو_ساف_داتاسيت_داتاسيت_سافير_ساف_قسّم": "ogb.io.save_dataset.DatasetSaver.save_split",
    "وجب_يو_ساف_داتاسيت_داتاسيت_سافير_كلينوب": "ogb.io.save_dataset.DatasetSaver.cleanup",
}

OGB_CONSTS = {
    "وجب_وتيلس_ورل_جبفاكتور": "ogb.utils.url.GBFACTOR",
}

IMPORT_MODULES = ['ogb', 'ogb.graphproppred.dataset', 'ogb.graphproppred.dataset_pyg', 'ogb.graphproppred.evaluate', 'ogb.graphproppred.mol_encoder', 'ogb.io.read_graph_pyg', 'ogb.io.read_graph_raw', 'ogb.io.save_dataset', 'ogb.linkproppred.dataset', 'ogb.linkproppred.dataset_pyg', 'ogb.linkproppred.evaluate', 'ogb.lsc.mag240m', 'ogb.lsc.pcqm4m', 'ogb.lsc.pcqm4m_pyg', 'ogb.lsc.pcqm4mv2', 'ogb.lsc.pcqm4mv2_pyg', 'ogb.lsc.utils', 'ogb.lsc.wikikg90m', 'ogb.lsc.wikikg90mv2', 'ogb.nodeproppred.dataset', 'ogb.nodeproppred.dataset_pyg', 'ogb.nodeproppred.evaluate', 'ogb.utils.features', 'ogb.utils.mol', 'ogb.utils.torch_util', 'ogb.utils.url', 'ogb.version']
IMPORT_CHECK = r"(?<![\w.])(?:ogb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OGB_HELP = [
    "# ogb - مكتبة ogb للغة APL",
]

_OGB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ogb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OGB_CONSTS:
        return OGB_CONSTS[word]
    if word in OGB_FUNCS:
        return OGB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OGB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OGB_TOKEN.sub(_ogb_replace, text)

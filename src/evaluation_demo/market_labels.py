"""Vietnamese presentation labels; V2 field names, values and scores stay intact."""

import re


KPI_LABELS = {
    'Hot Markets': 'Phân khúc được quan tâm',
    'Actionable Gaps': 'Cơ hội bổ sung',
    'Market Segments': 'Phân khúc đang xem',
    'Recommendations': 'Lượt đề xuất',
}
KIND_LABELS = {
    'Tất cả': 'Tất cả',
    'Hot Market': 'Phân khúc được quan tâm',
    'Blind Spot': 'Chưa có dòng máy',
    'Underrepresented': 'Còn ít lựa chọn',
}
MODE_LABELS = {
    'Priority Opportunity': 'Cơ hội ưu tiên',
    'Market Overview': 'Tổng quan thị trường',
    'Market Hotspot': 'Phân khúc được quan tâm',
    'Market Gap': 'Khoảng trống danh mục',
}
STATUS_LABELS = {
    'ready': 'Đủ dữ liệu',
    'low_interest': 'Chưa được quan tâm nhiều',
    'insufficient_evidence': 'Chưa đủ dữ liệu đánh giá',
    'insufficient_market_cohort': 'Chưa đủ phân khúc để so sánh',
    'undifferentiated': 'Chưa có khác biệt rõ về mức quan tâm',
    'unknown_coverage': 'Chưa đủ dữ liệu danh mục của nhà bán lẻ',
}


def status_label(value):
    return STATUS_LABELS.get(value, 'Cần kiểm tra thêm dữ liệu')


def segment_title(value):
    text = str(value).replace('Smartphone', 'Điện thoại').replace(' Niche ', ' nhóm khác ')
    text = re.sub(r'<(?=\d)', 'dưới ', text)
    text = re.sub(r'>(?=\d)', 'trên ', text)
    return re.sub(r'(\d)M\b', r'\1 triệu', text)

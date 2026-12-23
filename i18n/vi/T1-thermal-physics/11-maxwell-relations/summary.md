---
title: Tóm tắt
source: content/T1-thermal-physics/11-maxwell-relations/summary.md
source_hash: "7b44f461"
translator: agent
reviewed_by: ""
---

- Một độ dốc trong nhiệt động lực học phải ghi rõ biến được giữ cố định, như $(\partial U/\partial V)_T$. Với một mol nitơ ở \qty{300}{K}, độ dốc ấy bằng không, còn $(\partial U/\partial V)_S = -p$. Ba biến ràng buộc bởi một phương trình tuân theo quy tắc nghịch đảo và quy tắc vòng $(\partial x/\partial y)_z(\partial y/\partial z)_x(\partial z/\partial x)_y = -1$.
- Hệ số nở khối $\alpha_V = (1/V)(\partial V/\partial T)_p$ và hệ số nén đẳng nhiệt $\kappa_T = -(1/V)(\partial V/\partial p)_T$ mô tả cách vật đáp lại khi bị nung nóng và bị nén. Với khí lí tưởng, chúng là $1/T$ và $1/p$. Với nước ở \qty{25}{°C}, chúng là \qty{2.57e-4}{K^{-1}} và \qty{4.52e-10}{Pa^{-1}}. Nước kín trong một bình cứng tăng áp suất \qty{5.7}{bar} cho mỗi kelvin.
- Các đạo hàm hỗn hợp cấp hai của $U$, $H$, $F$ và $G$ bằng nhau. Từ đó có bốn hệ thức Maxwell, chẳng hạn $(\partial S/\partial V)_T = (\partial p/\partial T)_V$ và $(\partial S/\partial p)_T = -(\partial V/\partial T)_p$. Hình vuông của Chương 10 giúp nhớ chúng cùng với dấu.
- Bị nén ở nhiệt độ không đổi, entropy của vật thay đổi theo $(\partial S/\partial p)_T = -V\alpha_V$. Một kilôgam nước ở \qty{25}{°C} mất \qty{2.58}{J/K} khi bị nén thêm \qty{100}{bar}, so với \qty{2.63}{J/K} theo số liệu NIST.
- Hai nhiệt dung chênh nhau $C_p - C_V = TV\alpha_V^2/\kappa_T$, bằng $nR$ với khí lí tưởng. Với nước ở \qty{25}{°C}, công thức cho \qty{43.75}{J/(kg.K)}, đúng như số liệu. Với đồng, nó cho \qty{11.2}{J/(kg.K)}, bằng \qty{2.9}{\%} của $c_p$.
- Phương trình năng lượng $(\partial U/\partial V)_T = T(\partial p/\partial T)_V - p$ bằng không với khí lí tưởng, và bằng \qty{1.7e8}{Pa} với nước ở \qty{25}{°C}.
- Dây cao su tuân theo $\mathrm{d}U = T\,\mathrm{d}S + f\,\mathrm{d}L$ và $(\partial S/\partial L)_T = -(\partial f/\partial T)_L$. Ở chiều dài không đổi, lực căng của nó tăng tỉ lệ với $T$, nên năng lượng không phụ thuộc vào chiều dài. Lực kéo đến từ entropy của các chuỗi.
- Dây bị kéo nhanh tới gấp đôi chiều dài thì ấm lên \qty{0.23}{K}, tới gấp bốn thì ấm lên \qty{1.56}{K}. Dây treo vật nặng ngắn lại khi bị nung nóng, còn dây thép bị kéo nhanh thì lạnh đi.
- Trong số đọc mô phỏng của bài thực hành, đầu dò tăng \qty{0.50}{K} khi dây bị kéo tới ba lần chiều dài và giảm \qty{0.56}{K} khi thả. Dây treo chai \qty{1.00}{kg} ngắn đi \qty{1.3}{cm} khi không khí ấm thêm \qty{40}{K}, và độ cứng của nó tăng theo $T$.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(\partial x/\partial y)_z$ | độ dốc của $x$ theo $y$ khi giữ $z$ cố định | @sec:mxr-derivatives |
| $\alpha_V$ | hệ số nở khối | @sec:mxr-derivatives |
| $\kappa_T$ | hệ số nén đẳng nhiệt | @sec:mxr-derivatives |
| $f$ | lực căng của dây cao su | @sec:mxr-rubber |
| $L$, $L_0$ | chiều dài của dây, lúc kéo và lúc chưa kéo | @sec:mxr-rubber |
| $\lambda$ | độ giãn $L/L_0$ của dây | @sec:mxr-rubber |
| $A_0$ | tiết diện của dây lúc chưa kéo | @sec:mxr-rubber |
| $\mu$ | môđun trượt của cao su | @sec:mxr-rubber |
| $C_L$ | nhiệt dung của dây ở chiều dài không đổi | @sec:mxr-rubber |
| $\Omega$ | số hình dạng của một chuỗi | @sec:mxr-rubber |

---
title: "Tóm tắt"
source: content/T1-thermal-physics/10-free-energies/summary.md
source_hash: "baadc9f2"
translator: agent
reviewed_by: ""
---

- Trong căn phòng có nhiệt độ không đổi $T_0$, công lớn nhất mà một hệ sinh được là $T_0\,\Delta S - \Delta U$. Số hạng thứ hai là năng lượng hệ bỏ ra. Số hạng thứ nhất là nhiệt. Căn phòng góp thêm nó khi entropy của hệ tăng, và lấy đi khi entropy của hệ giảm. Một mol khí nở từ \qty{10}{bar} xuống \qty{1}{bar} cho tới \qty{5.71}{kJ}, và căn phòng trả tất cả.
- Hệ có thể tích tăng $\Delta V$ phải đẩy không khí ra, và việc ấy tốn $p_0\,\Delta V$. Phần còn lại là công có ích. Với mol khí ấy, nó bằng \qty{3.48}{kJ}.
- Công khả dụng là công có ích lớn nhất mà hệ sinh được trên đường đi tới nhiệt độ và áp suất của môi trường xung quanh. Nó không phải là năng lượng. Một kilôgam nước ở \qty{40}{°C} có nhiều hơn \qty{84}{kJ} năng lượng so với ở \qty{20}{°C}, nhưng chỉ có \qty{2.73}{kJ} công khả dụng. Một bình rỗng \qty{10}{L} không có năng lượng, mà có \qty{1.0}{kJ} công khả dụng.
- Năng lượng Helmholtz là $F = U - TS$. Ở nhiệt độ không đổi, hệ sinh công nhiều nhất bằng $-\Delta F$. Biến thiên của nó là $\mathrm{d}F = -S\,\mathrm{d}T - p\,\mathrm{d}V$, nên các độ dốc của nó là $-S$ và $-p$.
- Ở nhiệt độ không đổi và không lấy công ra, $F$ chỉ có thể giảm. $F$ thấp nhất là trạng thái cân bằng. Đó là sự dung hoà giữa năng lượng ít và entropy nhiều, với giá cả do nhiệt độ định ra. Khối nặng trên lớp đệm khí nằm yên ở chỗ $F$ thấp nhất, cũng là chỗ các lực cân bằng.
- Năng lượng Gibbs là $G = H - TS = U + pV - TS$. Ở nhiệt độ và áp suất không đổi, công có ích nhiều nhất bằng $-\Delta G$. Biến thiên của nó là $\mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p$.
- Một quá trình ở nhiệt độ và áp suất không đổi chỉ tự chạy nếu $\Delta G = \Delta H - T\,\Delta S \le 0$. Nước đá nhận năng lượng khi tan, thế mà trên \qty{0}{°C} thì $G$ của nó vẫn giảm. Ở điểm nóng chảy, nước đá và nước có cùng năng lượng Gibbs.
- $U$, $H$, $F$ và $G$ là bốn thế nhiệt động. Mỗi thế chứa mọi điều có thể biết về một chất khí, nếu được viết theo hai biến của riêng nó: $S$ và $V$; $S$ và $p$; $T$ và $V$; hoặc $T$ và $p$.
- Phép biến đổi Legendre đổi một biến lấy độ dốc đi với nó. $F$ ở nhiệt độ $T$ là độ cao mà tiếp tuyến có độ dốc $T$ của đường cong $U(S)$ cắt trục. Không có thông tin nào mất đi, và biến đổi thêm lần nữa thì $U$ trở lại.
- Viên pin giữ hai nửa của phản ứng cách xa nhau, nên electron phải đi qua dây dẫn. Điện áp lúc nghỉ của nó là suất điện động $\mathcal{E}$, và $\Delta G = -zF_\mathrm{c}\mathcal{E}$. Các chất định ra điện áp, còn kích cỡ định ra viên pin dùng được bao lâu. Với kẽm và mangan đioxit, các bảng số cho \qty{1.41}{V}.
- Viên pin làm việc chậm cho công $-\Delta G$ và nhận nhiệt lượng $T\,\Delta S$ của căn phòng. Nếu entropy của phản ứng giảm thì nhiệt lượng này đi ra. Độ dốc của điện áp theo nhiệt độ là $\Delta S/(zF_\mathrm{c})$.
- Trong căn phòng \qty{25}{°C}, pin nhiên liệu hiđro có thể biến 0,83 nhiệt của phản ứng thành công. Muốn được như thế, động cơ cần một vật nóng ở \qty{1750}{K}. Mỗi bên có giới hạn riêng, và cả hai giới hạn đều đến từ nguyên lí thứ hai.
- Trong thí nghiệm mô phỏng, viên pin AA cho điện trở \qty{10}{Ω} một công \qty{11.2}{kJ}, bằng \qty{85}{\%} của $-\Delta G$ tính theo bảng số. Một phần của số còn lại bị dòng điện làm mất ngay trong pin. Phóng chậm hơn thì mất ít hơn.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T_0$, $p_0$ | nhiệt độ và áp suất của môi trường xung quanh | @sec:fre-available-work |
| $W_\mathrm{max}$ | công lớn nhất mà hệ sinh được trong căn phòng ở $T_0$ | @sec:fre-available-work |
| $W_\mathrm{use}$ | công có ích, không kể công đẩy không khí ra | @sec:fre-available-work |
| $W_\mathrm{av}$ | công khả dụng | @sec:fre-available-work |
| $F$ | năng lượng Helmholtz, $U - TS$ | @sec:fre-helmholtz |
| $G$ | năng lượng Gibbs, $H - TS$ | @sec:fre-gibbs |
| $g(m)$ | biến đổi Legendre của hàm $f(x)$, với độ dốc $m$ | @sec:fre-gibbs |
| $F_\mathrm{c}$ | hằng số Faraday, điện tích của một mol electron | @sec:fre-cells |
| $z$ | số mol electron đi hết vòng cho một mol phản ứng | @sec:fre-cells |
| $\mathcal{E}$ | suất điện động, tức điện áp lúc nghỉ của pin | @sec:fre-cells |
| $T_\mathrm{h}$ | nhiệt độ vật nóng của động cơ | @sec:fre-cells |
| $R$, $r$ | điện trở của tải và điện trở trong của pin | @sec:fre-cell-lab |

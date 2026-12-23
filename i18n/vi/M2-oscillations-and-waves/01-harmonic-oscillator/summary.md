---
title: Tóm tắt
source: content/M2-oscillations-and-waves/01-harmonic-oscillator/summary.md
source_hash: "b3a29b5e"
translator: agent:m1ch10
reviewed_by: ""
---

- Một lực kéo một vật trở về vị trí cân bằng là một lực kéo về. Khi độ lớn của nó tỉ lệ với độ dịch chuyển, chuyển động là dao động điều hòa: $\ddot{x} = -\omega_0^2 x$, với $\omega_0 = \sqrt{k/m}$ cho một vật gắn vào lò xo. Gần một vị trí cân bằng bền, hầu hết mọi lực kéo về đều gần tuyến tính, nên phương trình này mô tả các chuyển động nhỏ của hầu hết mọi hệ.
- Trên một lò xo thẳng đứng, trọng lực dời vị trí cân bằng xuống một đoạn $\Delta = mg/k$ và không làm thay đổi chuyển động quanh vị trí đó. Chu kì là $T = 2\pi\sqrt{\Delta/g}$.
- Chu kì không phụ thuộc vào biên độ, vì phương trình là tuyến tính. Đơn vị cũng cho biết điều đó: một thời gian tạo từ $m$, $k$ và một độ dài không thể chứa độ dài đó. Cả hai lập luận đều không dùng được cho con lắc và cho lò xo có lực tỉ lệ với $x^3$.
- Nghiệm là $x = A\cos(\omega_0 t - \varphi)$, với biên độ $A$, tần số góc $\omega_0 = 2\pi f = 2\pi/T$ và pha ban đầu $\varphi$. Pha ban đầu là một thời gian tính theo đơn vị $T/2\pi$, không phải một góc trong không gian.
- Vị trí $x_0$ và vận tốc $v_0$ tại một thời điểm xác định chuyển động: $A = \sqrt{x_0^2 + (v_0/\omega_0)^2}$, và dấu của $x_0$ và $v_0$ cho biết cách chọn $\varphi$. Năng lượng của hiệu hai nghiệm cho thấy không có nghiệm nào khác.
- Dao động tử là bóng của một điểm chạy quanh đường tròn tham chiếu. Vận tốc đi trước vị trí một phần tư chu kì và có biên độ $A\omega_0$. Gia tốc là $-\omega_0^2 x$, luôn ngược chiều với độ dịch chuyển.
- Năng lượng là $E = \tfrac12 kA^2$ và không đổi. Động năng và thế năng dao động giữa $0$ và $E$ với tần số gấp đôi tần số của chuyển động, và mỗi đại lượng có giá trị trung bình $\tfrac12 E$ trong một chu kì.
- Biên độ phức $\tilde{x} = Ae^{-i\varphi}$ chứa biên độ và pha trong một số, và $x = \operatorname{Re}(\tilde{x}e^{i\omega_0 t})$. Một đạo hàm theo thời gian nhân $\tilde{x}$ với $i\omega_0$. Các dao động cùng tần số cộng với nhau như các mũi tên. Với tích, hãy lấy phần thực trước.
- Phương pháp của chương: chọn một tọa độ, tìm vị trí cân bằng, giữ lũy thừa bậc nhất của độ dịch chuyển, rồi chia độ cứng cho quán tính. Nó cho $g/L$ với một con lắc đơn, $mgd/I$ với một con lắc vật lí, $g/h$ với một vật nổi, $v^2 A_\mathrm{n}/(V\ell)$ với không khí trong một cái chai và $k/\mu$ với một phân tử.
- Một con lắc chỉ dao động điều hòa khi lắc nhỏ. Ở $60^\circ$, chu kì của nó dài hơn $2\pi\sqrt{L/g}$ 7 phần trăm.
- Một lò xo có khối lượng $m_\mathrm{s}$ thêm khối lượng hiệu dụng $m_\mathrm{eff} = m_\mathrm{s}/3$ vào tải của nó. Đồ thị của $T^2$ theo khối lượng treo là một đường thẳng với hệ số góc $4\pi^2/k$, gặp trục khối lượng tại $-m_\mathrm{eff}$. Một lực kéo về không tuyến tính hiện ra thành một đường cong trong đồ thị này, và chu kì của một dao động nhỏ phụ thuộc vào độ dốc tại chỗ $\mathrm{d}F/\mathrm{d}x$ của lực.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\omega_0$ | tần số góc riêng | @sec:sho-restoring-force |
| $\Delta$ | độ giãn của một lò xo treo khi vật đứng yên | @sec:sho-restoring-force |
| $A$ | biên độ | @sec:sho-solution |
| $\varphi$ | pha ban đầu | @sec:sho-solution |
| $C$ | hệ số của số hạng côsin | @sec:sho-solution |
| $S$ | hệ số của số hạng sin | @sec:sho-solution |
| $x_0$ | vị trí tại $t = 0$ | @sec:sho-solution |
| $v_0$ | vận tốc tại $t = 0$ | @sec:sho-solution |
| $E$ | năng lượng của dao động tử | @sec:sho-energy |
| $\langle g \rangle$ | giá trị trung bình của $g$ trong một chu kì | @sec:sho-energy |
| $\tilde{x}$ | biên độ phức | @sec:sho-complex |
| $T_0$ | chu kì của một con lắc khi biên độ nhỏ | @sec:sho-examples |
| $\theta_0$ | biên độ của một con lắc | @sec:sho-examples |
| $r_\mathrm{g}$ | bán kính quán tính | @sec:sho-examples |
| $\mu$ | khối lượng rút gọn | @sec:sho-examples |
| $m_\mathrm{s}$ | khối lượng của lò xo | @sec:sho-phone-spring |
| $m_\mathrm{eff}$ | khối lượng hiệu dụng của lò xo | @sec:sho-phone-spring |

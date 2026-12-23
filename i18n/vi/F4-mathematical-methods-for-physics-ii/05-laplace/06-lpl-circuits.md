---
title: Mạch điện trong mặt phẳng s
source: content/F4-mathematical-methods-for-physics-ii/05-laplace/06-lpl-circuits.md
source_hash: "bbb73725"
translator: agent
reviewed_by: ""
---

Vì sao phải viết phương trình vi phân cho mỗi mạch? @sec:lpl-derivatives làm vậy với vòng RLC, rồi mới biến đổi. Phép biến đổi có thể đi trước. Khi đó mỗi phần tử tuân theo quy tắc giản dị như định luật Ohm. Mạch thành phép đại số đọc thẳng từ sơ đồ.

## Tổng trở

Biến đổi định luật của từng phần tử ở trạng thái đứng yên. Viết $V$, $I$ cho biến đổi của điện áp và dòng điện qua phần tử. Điện trở có $V = R\,I$. Trong cuộn cảm, điện áp bằng $L$ nhân tốc độ biến thiên của dòng điện, nên $V = sL\,I$ theo @eq:lpl-derivative. Trong tụ điện, dòng điện bằng $C$ nhân tốc độ biến thiên của điện áp, nên $I = sC\,V$. Trường hợp nào cũng có $V = Z(s)\,I$, với tổng trở
$$ Z_R = R , \qquad Z_L = sL , \qquad Z_C = \frac{1}{sC} . $$ {#eq:lpl-impedance}
Giống điện trở, tổng trở mắc nối tiếp thì cộng lại, còn mắc song song thì ghép theo $1/Z = 1/Z_1 + 1/Z_2$. Trên trục $s = i\omega$, chúng là các tổng trở phức $i\omega L$ và $1/(i\omega C)$ của nguồn kích thích ổn định ở E1.

Phần tử không bắt đầu từ trạng thái đứng yên mang điều kiện ban đầu dưới dạng nguồn. Với tụ đã nạp tới $v_0$, @eq:lpl-derivative cho $I = sC\,V - C\,v_0$, nên $V = I/(sC) + v_0/s$. Tụ đã nạp là tổng trở $1/(sC)$ nối tiếp với nguồn bậc thang $v_0/s$, như ở hình (c) của @fig:lpl-impedance. Tương tự, cuộn cảm có dòng ban đầu $i_0$ là $sL$ nối tiếp với nguồn $L\,i_0$. Cú hích này giữ cho dòng điện tiếp tục chạy.

::: figure fig:lpl-impedance {fig=f4-05-impedance width=1}
Mạch ở phần mở đầu theo thời gian và theo $s$. (a) Theo thời gian, nguồn $x(t)$ cấp cho điện trở, cuộn cảm và tụ điện mắc nối tiếp. (b) Theo $s$, mỗi phần tử là một tổng trở: $R$, $sL$ và $1/(sC)$. Tụ điện nhận phần $V_C(s)$ của $X(s)$. (c) Tụ nạp tới $v_0$ là $1/(sC)$ nối tiếp với nguồn $v_0/s$.
:::

## Mạch chia

Trong vòng ở phần mở đầu, nguồn đẩy dòng $I = X/\bigl(R + sL + 1/(sC)\bigr)$ qua ba tổng trở nối tiếp. Tụ điện nhận phần của mình, như trong mạch chia điện áp gồm các điện trở:
$$ H_C(s) = \frac{V_C}{X} = \frac{1/(sC)}{R + sL + 1/(sC)} = \frac{1}{LC\,s^2 + RC\,s + 1} . $$
Đây là @eq:lpl-transfer-rlc, tìm được mà không cần phương trình vi phân. Các cực là nghiệm của $s^2 + 2\alpha s + \omega_0^2 = 0$, với $\alpha = R/2L$ và $\omega_0 = 1/\sqrt{LC}$ như ở @eq:lpl-rlc:
$$ p_\pm = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2} . $$ {#eq:lpl-rlc-poles}

::: example ex:lpl-rlc-current (Dòng điện sau khi đóng khóa)
Đóng khóa của mạch ở phần mở đầu vào \qty{5.0}{V}, với \qty{200}{\Omega}, \qty{100}{mH} và \qty{1.0}{\mu F} ban đầu đứng yên. Tìm dòng điện $I(t)$ và giá trị cực đại.

*Ước lượng.* Lúc đầu cuộn cảm giữ dòng điện bằng không. Cuối cùng tụ đầy chặn dòng lại. Ở giữa, cuộn cảm và tụ điện trao đổi năng lượng, và $\sqrt{L/C} = \qty{316}{\Omega}$ đặt thang cho dòng điện. Vậy hãy chờ đỉnh thấp hơn $\qty{5}{V}/\qty{316}{\Omega} = \qty{16}{mA}$.

*Lời giải.* Nguồn bậc thang là $V_0/s$, và vòng có tổng trở $R + sL + 1/(sC)$. Vậy
$$ I(s) = \frac{V_0/s}{R + sL + 1/(sC)} = \frac{V_0 C}{LC\,s^2 + RC\,s + 1} = \frac{V_0/L}{(s + \alpha)^2 + \omega_\mathrm{d}^2} . $$
Dòng của bảng ứng với $\sin\omega_\mathrm{d}t$, cùng độ dịch @eq:lpl-s-shift, cho
$$ I(t) = \frac{V_0}{L\,\omega_\mathrm{d}}\,e^{-\alpha t}\sin\omega_\mathrm{d}t , $$
với $V_0/(L\omega_\mathrm{d}) = 5/(0{,}100 \times 3000) = \qty{16.667}{mA}$. Độ dốc triệt tiêu khi $\tan\omega_\mathrm{d}t = \omega_\mathrm{d}/\alpha = 3$, tại $t = \arctan(3)/\omega_\mathrm{d} = \qty{0.41635}{ms}$. Ở đó $I = 16{,}667 \times e^{-0{,}41635} \times 0{,}94868 = \qty{10.427}{mA}$.

*Kiểm tra.* Đỉnh nằm dưới ước lượng \qty{16}{mA}. Theo quy tắc giá trị đầu @eq:lpl-final-value, $I(0^+) = \lim s\,I(s) = 0$, nên dòng điện bắt đầu từ không, đúng như cuộn cảm đòi hỏi. Khi đó điện áp trên điện trở là $\qty{200}{\Omega} \times \qty{10.427}{mA} = \qty{2.0854}{V}$, đúng đỉnh ở @fig:lpl-step.
:::

## Ba kiểu tắt dần

Dao động thay đổi thế nào khi $R$ tăng? Các cực @eq:lpl-rlc-poles trả lời. Tích của chúng là $\omega_0^2$, không phụ thuộc $R$, còn tổng là $-2\alpha = -R/L$. **Điện trở tới hạn**
$$ R_\mathrm{c} = 2\sqrt{\frac{L}{C}} $$ {#eq:lpl-critical}
làm $\alpha = \omega_0$ và chia cách mạch đáp ứng thành ba kiểu.

- Với $R < R_\mathrm{c}$, các cực là cặp phức $-\alpha \pm i\omega_\mathrm{d}$, với $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \alpha^2}$. Khoảng cách từ chúng tới $0$ là $\sqrt{\alpha^2 + \omega_\mathrm{d}^2} = \omega_0$, nên chúng nằm trên đường tròn bán kính $\omega_0$. Đáp ứng bậc thang vượt quá rồi dao động, như ở @ex:lpl-rlc-step. Mạch tắt dần yếu.
- Tại $R = R_\mathrm{c}$, hai cực gặp nhau tại $-\omega_0$ thành cực kép. Đáp ứng bậc thang là $V_0\bigl[1 - (1 + \omega_0 t)\,e^{-\omega_0 t}\bigr]$, tăng tới $V_0$ mà không vượt qua. Mạch tắt dần tới hạn.
- Với $R > R_\mathrm{c}$, các cực là số thực và tích của chúng vẫn bằng $\omega_0^2$. Một cực tiến về $0$, cực kia về $-\infty$. Cực chậm gần $0$ khiến đáp ứng bậc thang bò lên từ từ. Mạch tắt dần mạnh.

Với mạch ở phần mở đầu, $R_\mathrm{c} = 2\sqrt{0{,}100/(1{,}0 \times 10^{-6})} = \qty{632.46}{\Omega}$ và $\omega_0 = \qty{3162.3}{s^{-1}}$. Tại $R = 0$, các cực nằm tại $\pm i\omega_0$ trên trục ảo, và vòng dao động mãi. @fig:lpl-damping theo dõi các cực khi $R$ tăng tới \qty{1500}{\Omega}, lúc chúng tới \qty{-699}{s^{-1}} và \qty{-14301}{s^{-1}}. Đường đi này của các cực là **quỹ đạo nghiệm số**. Các đáp ứng bậc thang tại \qty{200}{\Omega}, \qty{632}{\Omega} và \qty{2000}{\Omega} ở @exr:lpl-critical cho thấy ba kiểu cạnh nhau.

E1 đo mức tắt dần bằng hệ số phẩm chất $Q = \omega_0/2\alpha$. Mạch ở phần mở đầu có $Q = 1{,}58$, còn mạch tới hạn có $Q = \tfrac{1}{2}$. Hệ số $Q$ cao đặt các cực gần trục ảo, nơi chúng dao động qua nhiều chu kì.

::: figure fig:lpl-damping {fig=f4-05-damping width=1 interactive=damping}
Các cực của mạch ở phần mở đầu khi $R$ thay đổi, với $L = \qty{100}{mH}$ và $C = \qty{1.0}{\mu F}$. (a) Mặt phẳng $s$ theo đơn vị \qty{1000}{s^{-1}}. Khi $R$ tăng từ $0$, các cực đi từ $\pm i\omega_0$ dọc đường tròn bán kính $\omega_0 = \qty{3162.3}{s^{-1}}$ (nét đứt). Chúng gặp nhau tại $-\omega_0$ (chấm) khi $R = R_\mathrm{c} = \qty{632.46}{\Omega}$, rồi tách ra dọc trục thực (nét liền). Các dấu chéo đánh dấu $R = \qty{200}{\Omega}$. (b) Đáp ứng bậc thang \qty{5.0}{V} tại \qty{200}{\Omega} (màu nhấn), tại $R_\mathrm{c}$ (nét liền) và tại \qty{1500}{\Omega} (nét chấm), với mức \qty{5}{V} (nét đứt). Trong hình động, thanh trượt đặt $R$, và các cực đi quanh đường tròn rồi gặp nhau trên trục thực tại $R_\mathrm{c}$.
:::

::: check chk:lpl-circuits
1. Tìm tổng trở của cuộn cảm \qty{10}{mH} nối tiếp với tụ điện \qty{1.0}{\mu F}. Tổng trở bằng không với $s$ nào?
2. Giữ $L = \qty{100}{mH}$ và $C = \qty{1.0}{\mu F}$, và đặt $R = \qty{1000}{\Omega}$. Tìm các cực. Đây là kiểu tắt dần nào?
3. Vì sao các cực phức của mạch RLC nối tiếp luôn cách $0$ một khoảng $\omega_0$?
:::

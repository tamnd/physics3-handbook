---
title: Chu trình Carnot
source: content/T1-thermal-physics/06-engines/04-eng-carnot.md
source_hash: "b1420c30"
translator: agent
reviewed_by: ""
---

Cho động cơ một nguồn nóng ở $T_\mathrm{h}$ và một nguồn lạnh ở $T_\mathrm{c}$. Chu trình nào lấy được nhiều công nhất từ mỗi jun nhiệt lượng? Sadi Carnot, một kĩ sư trẻ người Pháp, đặt câu hỏi này năm 1824 [@carnot1824]. Câu trả lời của ông không phụ thuộc vào hơi nước, không khí hay bất kì tác nhân nào khác. Nó chỉ phụ thuộc vào hai nhiệt độ.

## Ý tưởng của Carnot

Carnot thấy động cơ bỏ phí cơ hội ở đâu. Mỗi khi nhiệt chảy từ vật nóng sang vật nguội hơn mà không có động cơ nào ở giữa, dòng nhiệt ấy lẽ ra đã sinh được công mà lại không. Vậy động cơ tốt nhất không bao giờ để nhiệt đi qua một độ chênh nhiệt độ. Nó chỉ nhận nhiệt khi khí của nó ở $T_\mathrm{h}$, nhiệt độ của nguồn nóng. Nó chỉ nhả nhiệt khi khí ở $T_\mathrm{c}$. Ở giữa hai lúc ấy, khí phải đổi nhiệt độ mà không trao đổi chút nhiệt nào, nên nó phải đi theo đường đoạn nhiệt.

## Chu trình

Quy tắc của Carnot chỉ để lại một hình dạng cho chu trình tốt nhất. Nó gồm các đường đẳng nhiệt ở chỗ có nhiệt truyền qua và các đường đoạn nhiệt ở chỗ không có.

::: definition def:eng-carnot-cycle (Chu trình Carnot)
**Chu trình Carnot** gồm hai đường đẳng nhiệt và hai đường đoạn nhiệt, tất cả đều chuẩn tĩnh. Từ A sang B, khí nở ra ở $T_\mathrm{h}$ và lấy nhiệt lượng $Q_\mathrm{h}$ từ nguồn nóng. Từ B sang C, khí giãn đoạn nhiệt và nguội xuống $T_\mathrm{c}$. Từ C sang D, khí bị nén ở $T_\mathrm{c}$ và nhả nhiệt lượng $Q_\mathrm{c}$ cho nguồn lạnh. Từ D sang A, khí bị nén đoạn nhiệt và nóng lên trở lại $T_\mathrm{h}$.
:::

@fig:eng-carnot-pv vẽ chu trình này cho khí lí tưởng. Mỗi đường đẳng nhiệt đều thoải hơn mỗi đường đoạn nhiệt, nên đường đi là một tứ giác cong, đi theo chiều kim đồng hồ.

::: figure fig:eng-carnot-pv {fig=t1-06-carnot-pv width=0.8 interactive=eng-carnot}
Chu trình Carnot của \qty{0.096}{mol} không khí giữa \qty{500}{K} và \qty{300}{K}. A ở \qty{1.0}{L} và \qty{400}{kPa}, B ở \qty{2.0}{L}, C ở \qty{7.17}{L} và D ở \qty{3.59}{L}. Các đường đẳng nhiệt vẽ liền, các đường đoạn nhiệt vẽ nét đứt. Mỗi vòng, khí nhận \qty{277}{J} ở \qty{500}{K} và nhả \qty{166}{J} ở \qty{300}{K}. Phần tô màu là công, \qty{111}{J}.
:::

::: derivation der:eng-carnot (Nhiệt lượng trong chu trình Carnot của khí lí tưởng)
Trên đường đẳng nhiệt, nội năng của khí lí tưởng không đổi, nên nhiệt lượng khí nhận bằng công khí sinh ra. Theo @eq:hwk-isothermal-work,
$$ Q_\mathrm{h} = nRT_\mathrm{h}\ln\frac{V_\mathrm{B}}{V_\mathrm{A}} , \qquad Q_\mathrm{c} = nRT_\mathrm{c}\ln\frac{V_\mathrm{C}}{V_\mathrm{D}} . $$
Đường đoạn nhiệt từ B sang C và đường từ D sang A nối cùng hai nhiệt độ. Theo @eq:cal-adiabat-temp,
$$ T_\mathrm{h} V_\mathrm{B}^{\gamma - 1} = T_\mathrm{c} V_\mathrm{C}^{\gamma - 1} , \qquad T_\mathrm{h} V_\mathrm{A}^{\gamma - 1} = T_\mathrm{c} V_\mathrm{D}^{\gamma - 1} . $$
Chia đẳng thức thứ nhất cho đẳng thức thứ hai. Các nhiệt độ bị giản ước, và $(V_\mathrm{B}/V_\mathrm{A})^{\gamma - 1} = (V_\mathrm{C}/V_\mathrm{D})^{\gamma - 1}$, nên $V_\mathrm{B}/V_\mathrm{A} = V_\mathrm{C}/V_\mathrm{D}$. Vậy hai lôgarit (math3:N1) bằng nhau, và chia mỗi nhiệt lượng cho nhiệt độ tương ứng ta được
$$ \frac{Q_\mathrm{h}}{T_\mathrm{h}} = \frac{Q_\mathrm{c}}{T_\mathrm{c}} . $$ {#eq:eng-carnot-ratio}
:::

::: lean der:eng-carnot
Lean kiểm tra phép suy ra này với $\gamma > 1$. Bằng tích phân của Mathlib, nó tìm hai nhiệt lượng trên hai đường đẳng nhiệt. Cùng với hai đường đoạn nhiệt, nó chỉ ra rằng $Q_\mathrm{h}/T_\mathrm{h} = Q_\mathrm{c}/T_\mathrm{c}$ và hiệu suất là $1 - T_\mathrm{c}/T_\mathrm{h}$. Phương trình trạng thái và các đường đoạn nhiệt của Chương 4 là giả thiết ở đây.
:::

Hai đường đoạn nhiệt không góp gì vào công thực. Khi đi xuống, khí sinh công $C_V(T_\mathrm{h} - T_\mathrm{c})$, và khi đi lên, khí nhận đúng công ấy. Công thực đến từ các đường đẳng nhiệt, và @eq:eng-first-law cho $W_\mathrm{out} = Q_\mathrm{h} - Q_\mathrm{c}$.

## Hiệu suất Carnot

Thay @eq:eng-carnot-ratio vào @eq:eng-efficiency. Tỉ số $Q_\mathrm{c}/Q_\mathrm{h}$ bằng $T_\mathrm{c}/T_\mathrm{h}$, và hiệu suất chỉ còn phụ thuộc vào các nhiệt độ.

::: definition def:eng-carnot-efficiency (Hiệu suất Carnot)
**Hiệu suất Carnot** giữa nguồn nóng ở $T_\mathrm{h}$ và nguồn lạnh ở $T_\mathrm{c}$ là
$$ \eta_\mathrm{C} = 1 - \frac{T_\mathrm{c}}{T_\mathrm{h}} , $$ {#eq:eng-carnot}
với cả hai nhiệt độ tính bằng kelvin. Đó là hiệu suất của chu trình Carnot chạy giữa hai nguồn ấy.
:::

Với chu trình ở @fig:eng-carnot-pv, $\eta_\mathrm{C} = 1 - 300/500 = 0{,}40$, và quả thật $111/277 = 0{,}40$. Chu trình Stirling lí tưởng có bộ hồi nhiệt hoàn hảo ở @sec:eng-stirling cũng có hiệu suất ấy. Nó cũng chỉ nhận nhiệt ở $T_\mathrm{h}$ và chỉ nhả nhiệt ở $T_\mathrm{c}$, vì bộ hồi nhiệt trao đổi phần còn lại ngay trong động cơ.

Ta đã suy ra @eq:eng-carnot cho khí lí tưởng. Carnot khẳng định nhiều hơn thế. Không động cơ nào, dù loại gì, chạy giữa cùng hai nguồn lại làm tốt hơn, và mọi động cơ chạy ngược được đều làm tốt bằng. Chương 7 suy ra điều này từ nguyên lí thứ hai, dưới tên *định lí Carnot*. Ở đây ta dùng nó như một sự thật. Với mọi động cơ nhiệt chạy giữa $T_\mathrm{h}$ và $T_\mathrm{c}$,
$$ \eta \le 1 - \frac{T_\mathrm{c}}{T_\mathrm{h}} . $$ {#eq:eng-limit}
Đây là câu trả lời cho câu hỏi của chương. Động cơ chỉ biến được hết nhiệt lượng thành công nếu $T_\mathrm{c} = 0$. Mọi nguồn lạnh thật đều ở gần \qty{290}{K}, nên mọi động cơ đều phải nhả đi một phần lớn nhiệt lượng.

Giới hạn này chỉ cho kĩ sư biết phải làm gì. Nâng $T_\mathrm{h}$ lên, tới mức mà thép của nồi hơi và cánh tuabin chịu được. Hạ $T_\mathrm{c}$ xuống, bằng cách làm mát bằng nước sông hay nước biển chứ không bằng không khí ấm.

::: example ex:eng-steam-limit (Giới hạn của nhà máy điện than)
Một nhà máy điện than tạo hơi nước ở \qty{820}{K}, và bình ngưng của nó được làm mát bằng nước sông ở \qty{290}{K}. Tìm giới hạn Carnot của nhà máy, và so với các nhà máy điện than ở Hoa Kì, nơi năm 2025 biến 0,34 nhiệt lượng của than thành điện năng [@eia2025].

*Giải.* Theo @eq:eng-carnot, $\eta_\mathrm{C} = 1 - 290/820 = 1 - 0{,}354 = 0{,}646$.

*Kiểm tra.* Các nhà máy thật đạt $0{,}34/0{,}646 = 0{,}53$ giới hạn của chúng. Phần còn lại mất vào ma sát và vào nhiệt đi qua các độ chênh nhiệt độ, nhiều nhất là ở nồi hơi. @sec:eng-real xét vì sao nhà máy thật không thể tới gần giới hạn, ngay cả khi không có ma sát.
:::

::: example ex:eng-river (Nhà máy điện và dòng sông)
Một nhà máy điện phát công suất điện \qty{1.0}{GW} với hiệu suất 0,34. Nước làm mát của nó lấy từ một dòng sông mỗi giây chảy qua \qty{100}{m^3} nước. Tìm nhiệt lượng nhà máy nhả vào sông mỗi giây, và độ tăng nhiệt độ của nước sông.

*Giải.* Theo @eq:eng-efficiency, nhà máy lấy $\qty{1.0}{GW}/0{,}34 = \qty{2.94}{GW}$ từ nhiên liệu. Theo @eq:eng-first-law, nó nhả $2{,}94 - 1{,}0 = \qty{1.94}{GW}$ vào sông. Mỗi giây sông mang qua \qty{1.0e5}{kg} nước, với $c = \qty{4186}{J/(kg.K)}$, nên nước ấm lên
$$ \Delta T = \frac{\qty{1.94e9}{W}}{\qty{1.0e5}{kg/s} \times \qty{4186}{J/(kg.K)}} = \qty{4.6}{K} . $$

*Kiểm tra.* Nhà máy nhả vào sông một nhiệt lượng gần gấp đôi công suất điện của nó. Nước ấm chứa ít ôxi hơn cho cá, nên các nhà máy bên sông nhỏ dùng tháp giải nhiệt để nhả nhiệt vào không khí.
:::

::: simulation sim:eng-cycle (Bốn chu trình, từng đỉnh một) {sim=cycle}
Chương trình `sims/T1/cycle` đưa bốn chu trình của chương này đi từ đỉnh này sang đỉnh kia. Ở mỗi quá trình, nó tính công và nhiệt lượng bằng công thức, rồi kiểm tra nguyên lí thứ nhất trong từng quá trình và trong cả chu trình. Sau đó nó so mỗi hiệu suất với giới hạn Carnot giữa nhiệt độ cao nhất và thấp nhất của khí. Chu trình Otto với $r = 10$ đạt 0,602, còn giới hạn của nó là 0,880, vì khí trong đó nóng tới \qty{2500}{K}. Chu trình Diesel với $r = 18$ và $\rho = 2$ đạt 0,632 so với 0,843. Chu trình Carnot ở @fig:eng-carnot-pv đạt 0,400, đúng bằng giới hạn của nó. Món đồ chơi ở @ex:eng-toy đạt tới giới hạn 0,146 khi có bộ hồi nhiệt hoàn hảo, và chỉ được 0,0093 khi không có. Bạn đặt chu trình Otto bằng các cờ `-r` và `-t3`, chu trình Diesel bằng `-rd` và `-rho`, còn chất khí bằng `-gamma`. Chương trình cũng ghi ra các điểm của mỗi chu trình để vẽ giản đồ $p$-$V$.
:::

## Cuốn sách của Carnot

Năm 1824, ở tuổi 28, Carnot xuất bản cuốn *Suy ngẫm về động lực của lửa* [@carnot1824]. Ông coi nhiệt là một chất lưu, gọi là chất nhiệt, rơi từ vật nóng xuống vật lạnh như nước đổ qua bánh xe cối xay. Khi đó công phụ thuộc vào việc nhiệt rơi xa đến đâu, chứ không phụ thuộc vào chất mang nó. Bức tranh ấy sai, vì nhiệt lượng tới vật lạnh nhỏ hơn nhiệt lượng rời vật nóng. Vậy mà kết quả của ông vẫn đứng vững. Khoảng hai mươi lăm năm sau, Kelvin và Clausius giữ lại chu trình và giới hạn, còn bỏ đi chất nhiệt. Chương 7 kể câu chuyện ấy.

::: check chk:eng-carnot
1. Tìm hiệu suất Carnot giữa \qty{600}{K} và \qty{300}{K}.
2. Tìm hiệu suất ấy giữa nước sôi ở \qty{100}{°C} và căn phòng ở \qty{20}{°C}.
3. Mỗi vòng, một động cơ Carnot lấy \qty{1000}{J} ở \qty{500}{K} và nhả nhiệt ở \qty{300}{K}. Tìm $Q_\mathrm{c}$ và $W_\mathrm{out}$.
4. Một động cơ Carnot chạy giữa \qty{500}{K} và \qty{300}{K}. Cách nào làm hiệu suất tăng nhiều hơn: nguồn nóng nóng hơn \qty{10}{K}, hay nguồn lạnh lạnh hơn \qty{10}{K}?
:::

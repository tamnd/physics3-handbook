---
title: Điều kiện cân bằng
source: content/T1-thermal-physics/12-phase-equilibria/02-phs-equilibrium.md
source_hash: "d0c375a6"
translator: agent
reviewed_by: ""
---

Trong @ex:fre-ice, một kilôgam nước đá và một kilôgam nước có cùng năng lượng Gibbs ở \qty{0}{°C}, và chính điều ấy khiến \qty{0}{°C} là điểm nóng chảy. Các đường trong @fig:phs-water-diagram là điểm nóng chảy và nhiệt độ sôi ở mọi áp suất. Mục này biến kết quả của Chương 10 thành một quy tắc cho hai pha bất kì, và quy tắc ấy vẽ nên các đường.

## Thế hóa học

Một pha của chất tinh khiết đồng nhất ở mọi chỗ. Lượng gấp đôi, ở cùng nhiệt độ và áp suất, có năng lượng Gibbs gấp đôi. Vậy năng lượng Gibbs của một pha bằng số mol nhân với một đại lượng chỉ phụ thuộc vào $T$ và $p$.

::: definition def:phs-chemical-potential (Thế hóa học)
Với một chất tinh khiết ở một pha, **thế hóa học** $\mu$ là năng lượng Gibbs của chất cho mỗi mol:
$$ \mu(T, p) = \frac{G}{n} = \left(\frac{\partial G}{\partial n}\right)_{T,p} . $$ {#eq:phs-mu}
Nó đo bằng jun trên mol. Dạng thứ hai là phần năng lượng Gibbs mà hệ có thêm khi một mol nữa nhập vào ở nhiệt độ và áp suất không đổi.
:::

Chia @eq:fre-dg cho $n$. Với $S_\mathrm{m} = S/n$ và $V_\mathrm{m} = V/n$, entropy và thể tích của một mol,
$$ \mathrm{d}\mu = -S_\mathrm{m}\,\mathrm{d}T + V_\mathrm{m}\,\mathrm{d}p . $$ {#eq:phs-dmu}
Vậy $\mu$ giảm khi nhiệt độ tăng, giảm nhanh hơn với pha có entropy lớn hơn, còn theo áp suất thì tăng, tăng nhanh hơn với pha có thể tích lớn hơn. Với khí lí tưởng ở nhiệt độ không đổi, $V_\mathrm{m} = RT/p$, và @eq:phs-dmu cộng dồn thành
$$ \mu(T, p) = \mu(T, p_0) + RT\ln\frac{p}{p_0} . $$ {#eq:phs-mu-gas}
Chất lỏng có thể tích nhỏ và hầu như không đổi, nên $\mu$ của nó chỉ tăng thêm $V_\mathrm{m}(p - p_0)$. Với nước, $V_\mathrm{m} = \qty{1.81e-5}{m^3/mol}$, và thêm một atmôtphe chỉ cộng chưa tới \qty{2}{J/mol}.

## Chất đi theo chiều nào

Vì sao lại gọi nó là thế? Nhiệt đi từ nơi nhiệt độ cao sang nơi nhiệt độ thấp, và pit-tông dịch từ phía áp suất cao về phía áp suất thấp. Thế hóa học đóng vai trò tương tự với chất.

::: derivation der:phs-flow (Chất đi về phía thế hóa học thấp hơn)
Lấy $n_1$ mol một chất ở pha 1 và $n_2$ mol ở pha 2, cùng nhiệt độ và áp suất. Một bình điều nhiệt giữ nhiệt độ, và một pit-tông giữ áp suất. Năng lượng Gibbs của toàn hệ là
$$ G = n_1\mu_1(T, p) + n_2\mu_2(T, p) . $$
Giờ cho $\mathrm{d}n$ mol đi từ pha 1 sang pha 2. Khi đó $n_1$ giảm $\mathrm{d}n$ và $n_2$ tăng $\mathrm{d}n$, trong khi $T$ và $p$ giữ nguyên:
$$ \mathrm{d}G = (\mu_2 - \mu_1)\,\mathrm{d}n . $$
Theo @eq:fre-dg-rule, năng lượng Gibbs chỉ có thể giảm, nên $\mathrm{d}n$ cùng dấu với $\mu_1 - \mu_2$. Chất đi từ pha có thế hóa học cao hơn sang pha có thế hóa học thấp hơn. Nó chỉ ngừng đi theo cả hai chiều khi
$$ \mu_1(T, p) = \mu_2(T, p) . $$ {#eq:phs-equal-g}
:::

::: lean der:phs-flow
Lean kiểm tra phép suy ra này cho lượng chất chuyển đi bất kì, không chỉ lượng nhỏ. Hai thế hóa học được giữ không đổi. Lean chỉ ra rằng $G$ chỉ giảm khi chất đi về phía có $\mu$ thấp hơn. Nó cũng chỉ ra rằng $G$ không đổi với mọi lượng chất khi và chỉ khi $\mu_1 = \mu_2$.
:::

Hai pha thoả mãn điều kiện này thì ở **cân bằng pha**. Chúng có thể chung một lọ bao lâu cũng được, theo tỉ lệ nào cũng được, và đưa nhiệt vào hay rút nhiệt ra chỉ biến pha này thành pha kia. Nếu hai thế khác nhau, pha có thế cao hơn co lại cho tới khi biến mất.

Trong một cái hồ mùa đông, lớp băng phía trên có $\mu$ thấp hơn nước bên dưới. Nước đông lại ở mặt ranh giới, nhanh đúng bằng tốc độ không khí lạnh mang ẩn nhiệt đi. Sang xuân thì thứ tự đảo lại, và băng tan. Quy tắc này cũng quyết định áp suất của hơi trên một chất lỏng. Nếu hơi có $\mu$ cao hơn, nó ngưng tụ; nếu thấp hơn, chất lỏng bay hơi thêm. Cùng với @eq:phs-mu-gas, điều đó ấn định áp suất của hơi ở giá trị $p_\mathrm{s}(T)$, nơi hai thế bằng nhau.

## Đường và điểm

Vì sao mỗi áp suất có nhiệt độ sôi riêng? @eq:phs-equal-g là một phương trình với hai ẩn $T$ và $p$. Tập nghiệm của nó không phải một vùng của mặt phẳng, cũng không phải một điểm, mà là một đường. Chọn nhiệt độ, thì áp suất cân bằng theo đó mà định. Vì thế mỗi áp suất có một nhiệt độ sôi, và áp suất trong bình cacbon điôxit do nhiệt độ của nó quyết định (@ex:phs-cylinder).

Ba pha cân bằng cần cùng lúc $\mu_1 = \mu_2$ và $\mu_2 = \mu_3$. Đó là hai phương trình với hai ẩn, và nói chung chúng gặp nhau tại một điểm: điểm ba của @def:phs-triple-point. Bốn pha của một chất sẽ cần ba phương trình với hai ẩn, mà nói chung hệ ấy vô nghiệm. Vậy một chất tinh khiết không bao giờ có bốn pha cân bằng. Gibbs đã đếm theo cùng cách cho hỗn hợp [@gibbs1878]. Một hệ gồm $C$ chất ở $P$ pha được tự do thay đổi $F = C - P + 2$ biến mà vẫn cân bằng. Với một chất, $F = 3 - P$: hai với một pha, một với một đường, không với điểm ba.

## Hai đường của nước

@eq:phs-dmu cho biết mỗi đường $\mu$ cong ra sao. Ở áp suất không đổi, độ dốc của $\mu$ theo $T$ là $-S_\mathrm{m}$. Một mol hơi nước ở \qty{100}{°C} có $S_\mathrm{m} = \qty{132.5}{J/(mol.K)}$, còn một mol nước lỏng có \qty{23.5}{J/(mol.K)}. Vậy đường của hơi dốc xuống mạnh hơn năm lần, và hai đường cắt nhau một lần, ở nhiệt độ sôi (@fig:phs-gibbs). Dưới điểm ấy, chất lỏng có $\mu$ thấp hơn và là bền; trên điểm ấy, hơi là bền.

::: figure fig:phs-gibbs {fig=t1-12-gibbs width=0.9 interactive=phs-gibbs}
Thế hóa học của nước lỏng và của hơi nước theo nhiệt độ, từ số liệu NIST [@lemmon2026]. Cả hai tính từ mốc của bộ số liệu, trong đó chất lỏng ở điểm ba có năng lượng bằng không và entropy bằng không. Đường liền của hơi ứng với \qty{101.325}{kPa}, đường nét đứt ứng với \qty{33.7}{kPa}, áp suất trên đỉnh Everest [@west1983]. Đường của chất lỏng hầu như không dịch chuyển. Các giao điểm đánh dấu nhiệt độ sôi, \qty{99.97}{°C} và \qty{71.8}{°C}.
:::

Hạ áp suất xuống thì @eq:phs-mu-gas dời đường của hơi xuống một lượng $RT\ln(p/p_0)$. Ở \qty{33.7}{kPa} và gần \qty{345}{K}, lượng ấy là \qty{-3.16}{kJ/mol}, trong khi đường của chất lỏng dịch chừng một jun. Giao điểm trượt sang trái, về nhiệt độ thấp hơn, và trượt xa vì hai đường gặp nhau dưới một góc nhỏ. Đây là lời đáp đầu tiên cho câu hỏi của chương: trên núi, hơi có thế thấp hơn, nên chất lỏng nhường chỗ cho nó sớm hơn. @sec:phs-clapeyron tìm xem giao điểm dời đi bao xa.

::: example ex:phs-steam-table (Hai thế bằng nhau trong bảng hơi nước)
Ở \qty{373.15}{K}, số liệu NIST cho chất lỏng $h_\mathrm{l} = \qty{419.17}{kJ/kg}$ và $s_\mathrm{l} = \qty{1.3072}{kJ/(kg.K)}$. Với hơi, số liệu cho $h_\mathrm{v} = \qty{2675.6}{kJ/kg}$ và $s_\mathrm{v} = \qty{7.3541}{kJ/(kg.K)}$ [@lemmon2026]. Hãy thử @eq:phs-equal-g trên các số này.

*Giải.* Năng lượng Gibbs của một kilôgam là $h - Ts$. Với chất lỏng, nó là $419{,}17 - 373{,}15 \times 1{,}3072 = \qty{-68.61}{kJ/kg}$. Với hơi, nó là $2675{,}6 - 373{,}15 \times 7{,}3541 = \qty{-68.58}{kJ/kg}$. Với một mol nặng \qty{0.018015}{kg}, các giá trị ấy là $\mu_\mathrm{l} = \qty{-1.2360}{kJ/mol}$ và $\mu_\mathrm{v} = \qty{-1.2355}{kJ/mol}$.

*Kiểm tra.* Hiệu số \qty{0.03}{kJ/kg} nằm trong sai số làm tròn của $h_\mathrm{v}$, mà bảng chỉ cho tới hàng phần mười. Nó bằng một phần 75000 của ẩn nhiệt. Đẳng thức còn cho biết $h_\mathrm{v} - h_\mathrm{l} = T(s_\mathrm{v} - s_\mathrm{l})$, nên ẩn nhiệt bằng $T\,\Delta s$, như trong @eq:ent-melting.
:::

## Vì sao vũng nước khô

Vì sao một vũng nước ở \qty{25}{°C} khô trong một buổi chiều, dù còn xa nhiệt độ sôi? Quy tắc của thế hóa học giải thích điều đó. Hơi đáng kể ở đây là hơi nước trong không khí, với áp suất riêng phần của nó, và nó là một khí lí tưởng trộn lẫn với không khí. Chất lỏng cân bằng với hơi ở $p_\mathrm{s}$. Theo @eq:phs-mu-gas, hơi ở áp suất thấp hơn có $\mu$ thấp hơn, nên chất lỏng nhường chỗ cho nó.

::: example ex:phs-evaporation (Sức đẩy của không khí khô)
Ở \qty{25}{°C}, áp suất hơi bão hoà của nước là \qty{3169.9}{Pa} [@lemmon2026]. Không khí trong một căn phòng chứa hơi nước ở một nửa áp suất này: độ ẩm tương đối của nó là 50 %. Tìm $\mu_\mathrm{v} - \mu_\mathrm{l}$ cho nước của một vũng nước trong phòng này.

*Giải.* Theo @eq:phs-mu-gas, hơi ở $p = 0{,}5\,p_\mathrm{s}$ nằm dưới hơi ở $p_\mathrm{s}$ một lượng
$$ RT\ln 0.5 = 8.314 \times 298.15 \times (-0.6931) = \qty{-1718}{J/mol} . $$
Hơi ở $p_\mathrm{s}$ có $\mu$ bằng của chất lỏng. Vậy hơi trong phòng có $\mu$ thấp hơn vũng nước \qty{1718}{J/mol}, và nước rời khỏi vũng.

*Kiểm tra.* Chất lỏng nằm dưới không khí ở \qty{101.3}{kPa}, chứ không ở $p_\mathrm{s}$. Điều ấy nâng $\mu$ của nó thêm $V_\mathrm{m}(p - p_\mathrm{s}) = 1{,}81 \times 10^{-5} \times 98155 = \qty{1.78}{J/mol}$, chỉ bằng một phần nghìn hiệu số.
:::

Ở độ ẩm tương đối 100 %, hiệu số bằng không, và vũng nước trong bóng râm vẫn ướt. Trên mức ấy, hơi có $\mu$ cao hơn, và nước từ không khí đọng thành sương trên cốc lạnh. Tốc độ khô lại là chuyện khác: nó phụ thuộc vào việc hơi rời khỏi mặt nước nhanh tới đâu, vì thế gió giúp khô nhanh. Thế hóa học chỉ quyết định chiều đi và trạng thái cuối.

::: check chk:phs-equilibrium
1. Một viên nước đá ở \qty{-5}{°C} nằm trên một tảng nước đá ở \qty{-5}{°C}. Cái nào có $\mu$ cao hơn, và có gì xảy ra không?
2. Dùng @eq:phs-dmu giải thích vì sao đường $\mu$ của hơi dốc xuống theo $T$ mạnh hơn đường của chất lỏng.
3. Vì sao một chất tinh khiết không thể có bốn pha cân bằng?
4. Ở độ ẩm tương đối nào thì vũng nước không khô đi cũng không đầy thêm? Giải thích bằng @eq:phs-mu-gas.
:::

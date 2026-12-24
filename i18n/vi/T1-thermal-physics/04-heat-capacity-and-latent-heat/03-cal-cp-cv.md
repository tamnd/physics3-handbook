---
title: Hai nhiệt dung của chất khí
source: content/T1-thermal-physics/04-heat-capacity-and-latent-heat/03-cal-cp-cv.md
source_hash: "a53c0f73"
translator: agent
reviewed_by: ""
---

Hãy làm nóng một lượng khí trong một hộp thép kín, rồi làm nóng chính lượng khí ấy dưới một pit-tông tự do. Cách nào cần nhiều nhiệt lượng hơn cho mỗi kelvin? Với chất rắn, hai cách hầu như không khác nhau. Chất khí nở ra rất nhiều khi nóng lên, nên câu trả lời trở nên quan trọng. Nó cho chất khí hai nhiệt dung, và tỉ số của chúng chính là $\gamma$ của Chương 3.

## Làm nóng ở thể tích không đổi

Dùng chốt khoá pit-tông lại để thể tích không thể thay đổi (@fig:cal-two-heatings a). Khí không thực hiện công, và cũng không có công nào thực hiện lên khí, nên $W = 0$. Khi đó nguyên lí thứ nhất cho $Q = \Delta U$: toàn bộ nhiệt lượng đi vào nội năng. Nhiệt dung đo theo cách này là *nhiệt dung đẳng tích* $C_V$, tức nhiệt dung khi thể tích không đổi. Với một lần làm nóng nhỏ,
$$ \delta Q = \mathrm{d}U = C_V \,\mathrm{d}T . $$

Với khí lí tưởng, điều này xác định được $C_V$. Chương 3 đã tìm ra $U = \tfrac32 nRT$ cho khí đơn nguyên tử, nên $C_V = \tfrac32 nR$. Khí lưỡng nguyên tử như nitơ, hay không khí ở gần nhiệt độ phòng, có $U = \tfrac52 nRT$, nên $C_V = \tfrac52 nR$. Nội năng của khí lí tưởng chỉ phụ thuộc vào nhiệt độ. Vì vậy $\mathrm{d}U = C_V\,\mathrm{d}T$ đúng trong mọi quá trình, kể cả khi thể tích thay đổi.

::: figure fig:cal-two-heatings {fig=t1-04-two-heatings width=0.9}
Cùng một lượng khí được làm nóng theo hai cách. (a) Chốt khoá pit-tông, nên thể tích không đổi và không có công. Nhiệt lượng $Q = C_V\,\Delta T$ đi hết vào nội năng. (b) Pit-tông tự do dưới một quả nặng, nên áp suất không đổi. Khí nâng pit-tông lên và thực hiện công $W' = p\,\Delta V$, nên cần nhiệt lượng lớn hơn, $Q = C_p\,\Delta T$.
:::

## Làm nóng ở áp suất không đổi

Bây giờ rút chốt ra và đặt một quả nặng lên pit-tông (@fig:cal-two-heatings b). Áp suất của khí giữ ở giá trị $p$ đủ đỡ quả nặng. Khi nóng lên, khí nở thêm $\Delta V$ và nâng pit-tông. Công thực hiện lên khí là $W = -p\,\Delta V$, và khí thực hiện công $W' = p\,\Delta V$ lên pit-tông. Nguyên lí thứ nhất cho $\Delta U = Q - p\,\Delta V$, nên
$$ Q = \Delta U + p\,\Delta V . $$
Nhiệt lượng phải trả cho phần tăng nội năng và cả cho công nâng pit-tông. Nhiệt dung đo theo cách này là *nhiệt dung đẳng áp* $C_p$, tức nhiệt dung khi áp suất không đổi. Nó lớn hơn $C_V$.

::: derivation der:cal-cp-cv (Hiệu của hai nhiệt dung)
Xét $n$ mol khí lí tưởng ở áp suất không đổi $p$, và làm nó nóng thêm $\Delta T$. Nội năng của khí chỉ phụ thuộc vào $T$, nên $\Delta U = C_V\,\Delta T$, như khi thể tích không đổi. Định luật khí lí tưởng $pV = nRT$ ở $p$ không đổi cho $p\,\Delta V = nR\,\Delta T$. Do đó
$$ Q = C_V\,\Delta T + nR\,\Delta T = C_p\,\Delta T , $$
và
$$ C_p - C_V = nR . $$ {#eq:cal-cp-cv}
:::

Với một mol, hai nhiệt dung mol chênh nhau $R = \qty{8.314}{J/(mol.K)}$. Phần chênh này là công mà một mol khí thực hiện lên pit-tông cho mỗi kelvin. Làm nóng \qty{1}{mol} nitơ thêm \qty{10}{K}. Ở thể tích không đổi, việc này cần \qty{208}{J}. Ở áp suất không đổi, nó cần \qty{292}{J}, và \qty{84}{J} dôi ra dùng để nâng pit-tông.

## Entanpi

Ở áp suất không đổi, nhiệt lượng $Q = \Delta U + p\,\Delta V$ là độ biến thiên của một đại lượng duy nhất. Vì $p$ không đổi, $p\,\Delta V = \Delta(pV)$, và $Q = \Delta(U + pV)$.

::: definition def:cal-enthalpy (Entanpi)
**Entanpi** $H$ của một hệ là nội năng của hệ cộng với tích của áp suất và thể tích,
$$ H = U + pV . $$ {#eq:cal-enthalpy}
Nó là một hàm trạng thái, đo bằng jun. Trong một quá trình ở áp suất không đổi, khi không có công nào khác ngoài $p\,\mathrm{d}V$, nhiệt lượng bằng độ biến thiên entanpi, $Q = \Delta H$.
:::

Vậy $C_p$ là độ tăng entanpi cho mỗi kelvin ở áp suất không đổi. Cũng như thế, $C_V$ là độ tăng nội năng cho mỗi kelvin ở thể tích không đổi. Phần lớn các quá trình trong bếp hay trong phòng thí nghiệm diễn ra ngoài không khí, ở áp suất không đổi. Vì thế các nhà hoá học lập bảng entanpi chứ không lập bảng nội năng. Nhiệt nóng chảy và nhiệt hoá hơi ở @sec:cal-latent-heat cũng là những độ biến thiên entanpi.

## Tỉ số nhiệt dung

**Tỉ số nhiệt dung** có kí hiệu riêng, vì nó quyết định đường đoạn nhiệt dốc đến mức nào.

$$ \gamma = \frac{C_p}{C_V} . $$ {#eq:cal-gamma}

Với khí lí tưởng đơn nguyên tử, $C_V = \tfrac32 nR$ và $C_p = \tfrac52 nR$, nên $\gamma = 5/3$. Với khí lưỡng nguyên tử, $C_V = \tfrac52 nR$ và $C_p = \tfrac72 nR$, nên $\gamma = 7/5 = 1{,}40$. Đó là những giá trị mà Chương 3 đã dùng trong @eq:hwk-adiabat. Không khí chủ yếu gồm nitơ và oxi, nên ở gần nhiệt độ phòng nó có $\gamma = 1{,}40$.

@fig:cal-gas-heat-capacities kiểm tra các giá trị này bằng bảng số của NIST [@lemmon2026]. Tính cho một mol, heli có $C_V = \qty{12.473}{J/(mol.K)}$ và $C_p = \qty{20.786}{J/(mol.K)}$, tức $1{,}500R$ và $2{,}500R$, ở mọi nhiệt độ trong hình. Nitơ ở \qty{300}{K} có \qty{20.819}{J/(mol.K)} và \qty{29.172}{J/(mol.K)}, nên $\gamma = 1{,}401$. Cacbon điôxit ở \qty{300}{K} có \qty{29.018}{J/(mol.K)} và \qty{37.524}{J/(mol.K)}, và $\gamma = 1{,}293$. Với mọi chất khí, hiệu $C_p - C_V$ luôn gần bằng $R$, lệch không quá \qty{4}{\%} ngay cả với cacbon điôxit ở \qty{250}{K}.

::: figure fig:cal-gas-heat-capacities {fig=t1-04-gas-heat-capacities width=1}
Heli, nitơ và cacbon điôxit ở \qty{1}{atm}, từ \qty{250}{K} đến \qty{1000}{K} [@lemmon2026]. (a) Các nhiệt dung mol tính theo đơn vị $R$: $C_p$ là đường liền, $C_V$ là đường đứt nét. Hai đường của mỗi chất khí luôn cách nhau khoảng $R$. (b) Tỉ số $\gamma$ của chúng.
:::

Nhiệt dung của nitơ và cacbon điôxit tăng theo nhiệt độ. Ở \qty{1000}{K}, một mol nitơ có $C_V = \qty{24.386}{J/(mol.K)}$, tức $2{,}93R$, còn cacbon điôxit có \qty{46.000}{J/(mol.K)}. Các nguyên tử trong những phân tử này có thể dao động qua lại với nhau. Ở nhiệt độ phòng, phần lớn phân tử không đủ năng lượng để bắt đầu dao động, còn ở nhiệt độ cao hơn thì ngày càng nhiều phân tử đủ. Vật lí cổ điển không giải thích được sự thức dậy này. Q1 cho thấy nó bắt nguồn từ các quy tắc lượng tử về năng lượng của dao động. Khi $C_V$ tăng, $\gamma$ giảm, còn 1,34 với nitơ và 1,18 với cacbon điôxit ở \qty{1000}{K}.

## Đường đoạn nhiệt

Chương 3 đã nêu mà không chứng minh rằng khí lí tưởng trong một quá trình đoạn nhiệt chuẩn tĩnh giữ cho tích $pV^\gamma$ không đổi. Giờ đã có $C_V$ và $\gamma$, ta có thể suy ra định luật này.

::: derivation der:cal-adiabat (Đường đoạn nhiệt của khí lí tưởng)
Xét $n$ mol khí lí tưởng có $C_V$ không đổi. Trong một bước nhỏ chuẩn tĩnh không trao đổi nhiệt, nguyên lí thứ nhất cho $\mathrm{d}U = -p\,\mathrm{d}V$. Với khí lí tưởng, $\mathrm{d}U = C_V\,\mathrm{d}T$ và $p = nRT/V$, nên
$$ C_V\,\mathrm{d}T = -\frac{nRT}{V}\,\mathrm{d}V . $$
Chia cho $C_V T$. Theo @eq:cal-cp-cv và @eq:cal-gamma, $nR/C_V = (C_p - C_V)/C_V = \gamma - 1$, nên
$$ \frac{\mathrm{d}T}{T} = -(\gamma - 1)\,\frac{\mathrm{d}V}{V} . $$
Đây là một phương trình vi phân tách biến (math3:N1). Lấy tích phân mỗi vế từ trạng thái 1 đến trạng thái 2. Mỗi vế cho một hàm lôgarit, $\ln(T_2/T_1) = -(\gamma - 1)\ln(V_2/V_1)$. Vậy với hai trạng thái bất kì trên một đường đoạn nhiệt
$$ T_1 V_1^{\gamma - 1} = T_2 V_2^{\gamma - 1} . $$ {#eq:cal-adiabat-temp}
Thay $T = pV/(nR)$ vào mỗi vế rồi nhân với $nR$. Ta được $p_1 V_1^\gamma = p_2 V_2^\gamma$, chính là @eq:hwk-adiabat.
:::

::: lean der:cal-adiabat
Lean kiểm tra phép suy ra này cho khí lí tưởng có $C_V \ne 0$ không đổi. Từ nguyên lí thứ nhất khi không có nhiệt, tại mọi thể tích $V > 0$, nó chỉ ra rằng $TV^{\gamma-1}$ và $pV^\gamma$ có cùng giá trị ở hai thể tích bất kì. Phương trình trạng thái, $U = C_V T$ và @eq:cal-cp-cv là giả thiết ở đây. Lean cũng kiểm tra @der:cal-cp-cv từ chính các định luật đó.
:::

Phép suy luận cần $\gamma$ không đổi trong suốt quá trình. Theo @fig:cal-gas-heat-capacities, điều đó đúng tốt với heli ở mọi nhiệt độ, và với không khí trong khoảng từ \qty{250}{K} đến \qty{500}{K}.

@fig:cal-adiabat vẽ một đường đoạn nhiệt và một đường đẳng nhiệt của không khí qua cùng một trạng thái. Đường đoạn nhiệt dốc hơn. Khi ta nén khí mà không cho nhiệt thoát ra, công thực hiện lên khí làm nó nóng lên, và khí nóng hơn thì đẩy lại mạnh hơn. Ở nửa thể tích, đường đẳng nhiệt đạt \qty{200}{kPa}, còn đường đoạn nhiệt đạt \qty{264}{kPa}.

::: figure fig:cal-adiabat {fig=t1-04-adiabat width=0.8 interactive=cal-adiabat}
Một đường đẳng nhiệt (màu xám) và một đường đoạn nhiệt (có màu) của không khí, với $\gamma = 1{,}40$, đi qua trạng thái \qty{100}{kPa} và \qty{1.0}{L}. Ở \qty{0.5}{L}, đường đẳng nhiệt cho \qty{200}{kPa} còn đường đoạn nhiệt cho \qty{264}{kPa}.
:::

::: example ex:cal-pump (Lại là chiếc bơm xe đạp)
Lấy chiếc bơm của @ex:hwk-pump. Nó chứa không khí ở \qty{20}{°C}, và bạn đẩy cán bơm thật nhanh tới nửa thể tích, với đầu ra bị bịt kín. Tìm nhiệt độ cuối từ @eq:cal-adiabat-temp.

*Giải.* Trong @eq:cal-adiabat-temp, $\gamma - 1 = 0{,}4$ với không khí. Do đó
$$ T_2 = T_1 \left(\frac{V_1}{V_2}\right)^{0.4} = \qty{293.15}{K} \times 2^{0.4} = \qty{386.8}{K} , $$
tức \qty{113.7}{°C}.

*Kiểm tra.* @ex:hwk-pump đã tìm ra khoảng \qty{114}{°C} từ áp suất và định luật khí lí tưởng, cùng một đáp số theo một con đường khác. Một cú đẩy nhanh trên chiếc bơm thật không đạt tới mức này. Nhiệt thoát vào thân bơm trong lúc đẩy, và không khí trong ống dẫn làm thể tích lớn thêm.
:::

::: check chk:cal-cp-cv
1. Tìm $C_V$ và $C_p$ của \qty{2.0}{mol} argon, một khí đơn nguyên tử.
2. Bạn làm nóng \qty{1.0}{mol} không khí thêm \qty{20}{K}, một lần ở thể tích không đổi và một lần ở áp suất không đổi. Tìm nhiệt lượng trong mỗi trường hợp, với $C_V = \tfrac52 nR$.
3. Dùng các giá trị NIST của cacbon điôxit ở \qty{300}{K} để tìm $C_p - C_V$. So sánh với $R$.
4. Heli bị nén nhanh từ \qty{300}{K} xuống còn một phần ba thể tích. Tìm nhiệt độ cuối của nó.
:::

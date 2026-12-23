---
title: Đông đặc, áp suất và muối
source: content/B1-physics-of-everyday-things/07-boiling-freezing-and-pressure/05-bol-freezing.md
source_hash: "2e111573"
translator: agent
reviewed_by: ""
---

Những người bán kem tự làm bằng tay chèn quanh thùng quay kem bằng đá đập vụn và vài nắm muối hột. Hãy thử với một lon nước ngọt. Chèn trong đá không trộn muối, lon nguội đi chậm. Chèn trong đá trộn muối, chỉ vài phút là lon đủ lạnh để uống, và sương giá bám lên vỏ lon. Nước đá ở $\qty{0}{°C}$ không thể làm lạnh thứ gì xuống dưới $\qty{0}{°C}$, vậy cái lạnh từ đâu ra? Áp suất đã dời nhiệt độ sôi đi khá xa. Trước hết ta hỏi liệu nó có dời cả điểm đông đặc không, rồi mới quay sang muối.

## Áp suất hầu như không dời điểm đông đặc

Phương trình Clausius-Clapeyron (@eq:bol-cc-slope) có được từ sự cân bằng giữa nước và hơi của nó. Lập luận ấy đúng ở mọi ranh giới giữa hai pha. Dọc theo đường mà trên đó nước đá và nước cùng tồn tại, nhiệt độ nóng chảy thay đổi theo áp suất như
$$ \frac{\mathrm{d}T}{\mathrm{d}p} = \frac{T\,\Delta v}{\Delta h} , $$ {#eq:bol-clapeyron}
trong đó $\Delta h$ là nhiệt ẩn của sự chuyển pha, tức độ biến thiên entanpi của mỗi kilôgam, và $\Delta v$ là độ biến thiên thể tích của nó. Với sự sôi, $\Delta v$ lớn, vì một kilôgam hơi nước chiếm hơn một mét khối. Thay $\Delta v \approx RT/(pM)$ và $\Delta h = L_\mathrm{v}$ vào @eq:bol-clapeyron, ta lại được @eq:bol-cc-slope.

Với sự nóng chảy, $\Delta v$ rất nhỏ, và nó âm. Nước ở $\qty{0.01}{°C}$ có khối lượng riêng $\qty{999.79}{kg/m^3}$ [@lemmon2026], còn nước đá có $\qty{916.7}{kg/m^3}$ [@haynes2016]. Một kilôgam nước đá chiếm $\qty{1.0909e-3}{m^3}$, và khi tan nó co lại còn $\qty{1.0002e-3}{m^3}$. Vậy $\Delta v = \qty{-9.07e-5}{m^3/kg}$, và với $\Delta h = L_\mathrm{f} = \qty{334}{kJ/kg}$,
$$ \frac{\mathrm{d}T}{\mathrm{d}p} = \frac{\qty{273.15}{K} \times (\qty{-9.07e-5}{m^3/kg})}{\qty{334e3}{J/kg}} = \qty{-7.41e-8}{K/Pa} . $$
Thêm một atmôtphe chỉ hạ điểm nóng chảy $\qty{0.0075}{K}$. Nồi áp suất thêm một atmôtphe và nâng nhiệt độ sôi lên $\qty{20}{K}$. Cùng lực ép ấy dời điểm nóng chảy chưa tới một phần trăm kelvin. Ép nước đá đúng là giúp nó tan, vì nước chiếm ít chỗ hơn nước đá, nhưng hiệu ứng này quá nhỏ để nhận ra trong bếp.

## Muối trong nước

Muối làm được điều mà áp suất không làm được. Nước biển đông đặc ở gần $\qty{-2}{°C}$, và nước muối trong thùng quay kem vẫn lỏng ở nhiệt độ thấp hơn thế nhiều. Để thấy vì sao, hãy nhìn ranh giới giữa nước đá và nước ở $\qty{0}{°C}$ (@fig:bol-brine). Các phân tử luôn rời khỏi nước đá, bị chuyển động của chính chúng làm bật ra, và các phân tử từ nước nhập vào nước đá. Ở $\qty{0}{°C}$ hai dòng này bằng nhau, nên nước đá không lớn thêm cũng không nhỏ đi.

::: figure fig:bol-brine {fig=b1-07-brine width=1}
Nước đá và nước ở điểm nóng chảy, vẽ bằng các chấm, không theo tỉ lệ. (a) Nước tinh khiết: mỗi giây có bao nhiêu phân tử nhập vào nước đá thì có bấy nhiêu phân tử rời đi. (b) Nước muối: các ion chiếm một số chỗ trong chất lỏng, nên ít phân tử nước tới được nước đá hơn, và số rời đi nhiều hơn số nhập vào.
:::

Giờ hãy hòa tan một ít muối. Mỗi hạt muối tách thành các ion natri và clo, lan ra khắp nước. Chúng chiếm một số chỗ sát nước đá, nên mỗi giây có ít phân tử nước tới đó hơn. Bản thân nước đá không chứa muối, và các phân tử rời khỏi nó nhanh như trước. Số rời đi nhiều hơn số nhập vào, và nước đá tan. Muốn dừng sự tan, ta phải làm chậm sự rời đi, tức là làm lạnh. Điểm đông đặc hạ xuống cho tới khi hai dòng lại bằng nhau.

Độ hạ phụ thuộc vào số hạt được hòa tan, không phụ thuộc vào chúng là hạt gì. Gọi $b$ là lượng chất tan, tính bằng mol, trong mỗi kilôgam nước. Mỗi đơn vị công thức vỡ thành $i$ hạt, nên $i = 2$ với muối ăn. Với dung dịch loãng, sự cân bằng của hai dòng cho
$$ \Delta T_\mathrm{f} = i K_\mathrm{f}\, b , \qquad K_\mathrm{f} = \frac{R T_\mathrm{f}^2}{L_\mathrm{f}} , $$ {#eq:bol-freezing}
trong đó $T_\mathrm{f} = \qty{273.15}{K}$ là điểm đông đặc của nước tinh khiết và $\Delta T_\mathrm{f}$ là độ hạ dưới điểm ấy. Bạn có thể suy ra nó từ áp suất hơi ở @exr:bol-freezing-derive. Với $L_\mathrm{f} = \qty{334}{kJ/kg}$, $K_\mathrm{f} = \qty{1.857}{K kg/mol}$.

::: definition def:bol-freezing-depression (Độ hạ điểm đông đặc)
**Độ hạ điểm đông đặc** $\Delta T_\mathrm{f}$ là lượng mà một chất tan làm hạ điểm đông đặc của một chất lỏng. Trong dung dịch loãng, nó tăng tỉ lệ với số hạt tan trong mỗi kilôgam chất lỏng, như ở @eq:bol-freezing.
:::

::: example ex:bol-brine (Nước muối cho thùng quay kem)
Một dung dịch nước muối có 5 phần trăm muối theo khối lượng, và một dung dịch khác có 15 phần trăm. Tìm điểm đông đặc của mỗi dung dịch từ @eq:bol-freezing, rồi so với dữ liệu.

*Ước lượng.* Một mol muối, $\qty{58}{g}$, trong một kilôgam nước cho hai mol hạt, nên độ hạ vào khoảng $2 \times \qty{1.9}{K}$. Dung dịch thứ nhất chứa khoảng chừng ấy muối, nên nó sẽ đông đặc ở gần $\qty{-4}{°C}$.

*Lời giải.* Một kilôgam dung dịch thứ nhất chứa $\qty{0.050}{kg}$ muối trong $\qty{0.950}{kg}$ nước. Với khối lượng mol $\qty{0.05844}{kg/mol}$,
$$ b = \frac{0.050}{0.950 \times \qty{0.05844}{kg/mol}} = \qty{0.9006}{mol/kg} . $$
Khi đó $\Delta T_\mathrm{f} = 2 \times \qty{1.857}{K kg/mol} \times \qty{0.9006}{mol/kg} = \qty{3.34}{K}$, và dung dịch đông đặc ở $\qty{-3.34}{°C}$. Dung dịch thứ hai có $b = 0{,}15/(0{,}85 \times 0{,}05844) = \qty{3.0197}{mol/kg}$ và theo mô hình thì đông đặc ở $\qty{-11.22}{°C}$. Điểm đông đặc đo được là $\qty{-3.03}{°C}$ và $\qty{-11.03}{°C}$ [@bodnar1993].

*Kiểm tra.* Ở 5 phần trăm, mô hình thấp hơn dữ liệu $\qty{0.3}{K}$, sai khoảng một phần mười. Các ion hút lẫn nhau, nên mỗi đơn vị muối tác dụng như ít hơn hai hạt tự do. Quy tắc này được lập cho dung dịch loãng, và 5 phần trăm thì không loãng.
:::

@tbl:bol-brine đặt mô hình cạnh dữ liệu trên cả khoảng nồng độ. Tới 10 phần trăm, độ hạ theo mô hình lớn hơn dữ liệu khoảng một phần mười. Giữa 15 và 20 phần trăm hai bên cắt nhau, và trên đó dữ liệu xuống thấp hơn mô hình. Trong nước muối đặc, mỗi ion giữ quanh mình một lớp vỏ phân tử nước. Chỗ nước ấy không còn tự do, nên muối tác dụng như thể nó được hòa tan trong ít nước hơn.

: Điểm đông đặc của nước muối theo @eq:bol-freezing và theo dữ liệu [@bodnar1993]. {#tbl:bol-brine}

| Muối theo khối lượng (%) | $b$ (mol/kg) | Mô hình (°C) | Dữ liệu (°C) |
|---:|---:|---:|---:|
| 1 | 0,1728 | −0,64 | −0,57 |
| 3,5 | 0,6206 | −2,30 | −2,07 |
| 5 | 0,9006 | −3,34 | −3,03 |
| 10 | 1,9013 | −7,06 | −6,61 |
| 15 | 3,0197 | −11,22 | −11,03 |
| 20 | 4,2779 | −15,89 | −16,71 |

Lập luận ấy cũng đúng ở đầu bên kia. Các hạt tan chiếm chỗ ở mặt nước, nên ít phân tử thoát vào không khí hơn, và $p_\mathrm{s}$ giảm đi một chút. Nước phải nóng hơn mới sôi, thêm $\Delta T_\mathrm{b} = i K_\mathrm{b}\, b$ với $K_\mathrm{b} = R T_\mathrm{b}^2/L_\mathrm{v} = \qty{0.513}{K kg/mol}$. Hằng số này nhỏ vì $L_\mathrm{v}$ lớn. Một nhúm muối trong nồi nước luộc mì hầu như không đổi nhiệt độ sôi của nó (@mis:bol-pasta-salt).

## Nước đá và muối

Giờ ta trả lời được câu hỏi về cái lon trong đá. Đá đập vụn luôn ướt ở mặt ngoài. Muối tan trong lớp nước mỏng này và tạo ra nước muối đặc, có điểm đông đặc thấp hơn $\qty{0}{°C}$ nhiều. Nước đá chạm vào nước muối giờ nóng hơn điểm đông đặc của chất lỏng quanh nó, nên nó tan.

Sự tan cần $L_\mathrm{f}$ cho mỗi kilôgam, và không có gì từ bên ngoài cấp đủ nhanh. Vì vậy nhiệt lấy từ nước đá, nước muối và cái lon, và tất cả đều lạnh đi. Hỗn hợp càng lạnh thì càng cần nhiều muối để giữ nước muối ở thể lỏng, và càng nhiều nước đá tan vào đó. Sự giảm nhiệt độ dừng lại khi nước muối chứa nhiều muối nhất có thể ở nhiệt độ ấy.

@fig:bol-freezing cho thấy điều đó xảy ra ở đâu. Điểm đông đặc hạ xuống khi lượng muối tăng, cho tới khi đường cong gặp một đường nằm ngang ở $\qty{-21.2}{°C}$ và 23,2 phần trăm muối [@bodnar1993]. Dưới điểm này không chất lỏng nào tồn tại được: nước muối đông đặc cùng một lúc thành một hỗn hợp tinh thể nước đá và tinh thể muối.

::: definition def:bol-eutectic (Điểm cùng tinh)
**Điểm cùng tinh** của hai chất là nhiệt độ thấp nhất mà ở đó một hỗn hợp lỏng của chúng còn tồn tại được, cùng với thành phần của hỗn hợp ấy. Với muối và nước, đó là $\qty{-21.2}{°C}$ ở 23,2 phần trăm muối theo khối lượng.
:::

::: figure fig:bol-freezing {fig=b1-07-freezing width=0.85}
Điểm đông đặc của nước muối theo lượng muối tính theo khối lượng. Đường liền là đường khớp với dữ liệu đo [@bodnar1993], và đường nét đứt là mô hình của @eq:bol-freezing. Đường cong kết thúc ở điểm cùng tinh, $\qty{-21.2}{°C}$ và 23,2 phần trăm muối. Dưới đường cong, nước đá hình thành trong nước muối. Dưới đường ở $\qty{-21.2}{°C}$, cả hỗn hợp là nước đá và muối ở thể rắn.
:::

Vì vậy một hỗn hợp nước đá và muối lạnh dần về phía $\qty{-21.2}{°C}$. Trong một cái bát thật, nó dừng lại còn cách vài kelvin, vì nhiệt rò vào từ không khí và từ tay. Như thế đã đủ lạnh để làm đông kem, vốn chủ yếu là nước có đường và chất béo hòa trong đó. Cũng vật lí ấy làm sạch băng trên đường ở các nước lạnh. Muối không làm tan được nước đá dưới $\qty{-21.2}{°C}$, và ở nhiệt độ cao hơn đó một khoảng thì nó tác dụng chậm, nên khi rét đậm người ta rải cát lên đường.

::: check chk:bol-freezing
1. Một áp suất mười atmôtphe ép lên nước đá. Điểm nóng chảy của nó thay đổi bao nhiêu, và theo chiều nào?
2. Tìm điểm đông đặc của nước muối có 10 phần trăm muối theo khối lượng từ @eq:bol-freezing. Ở đây mô hình cho giá trị quá cao hay quá thấp?
3. Vì sao một hỗn hợp nước đá và muối không thể lạnh xuống dưới $\qty{-21.2}{°C}$?
:::

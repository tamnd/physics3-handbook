---
title: Nấu ăn
source: content/B1-physics-of-everyday-things/06-cooking/index.md
source_hash: "3cc9db0e"
translator: agent
reviewed_by: ""
---

::: figure fig:cok-opening {fig=b1-06-opening width=1}
Ba quả trứng $\qty{60}{g}$ bổ đôi sau 3, 6 và 9 phút trong nước sôi, lấy ra từ tủ lạnh ở $\qty{4}{°C}$. Lớp tô màu là phần nóng hơn $\qty{63}{°C}$, còn đường tròn nét đứt là mép lòng đỏ. Các hình được vẽ từ mô hình của @sec:cok-egg, không phải ảnh chụp: mỗi quả trứng là một hình cầu, và màu chỉ nhiệt độ chứ không chỉ độ đông đặc. Con số dưới mỗi quả trứng là nhiệt độ ở tâm của nó.
:::

Hãy lấy một quả trứng từ tủ lạnh thả vào nước sôi và vớt ra sau ba phút. Bổ đôi nó ra, bạn thấy phía ngoài đã nóng còn phần giữa vẫn lạnh. Đợi sáu hoặc chín phút, lớp nóng lan dần vào trong, về phía lòng đỏ (@fig:cok-opening). Nước bên ngoài lúc nào cũng ở $\qty{100}{°C}$. Thời gian được dùng để đưa nhiệt từ vỏ vào tới tâm.

Vậy câu hỏi của chương này là câu hỏi về kích thước. Nếu luộc một quả trứng nhỏ mất năm phút, thì quả trứng rộng gấp đôi cần bao lâu? Phần lớn mọi người đoán mười phút. Đáp án gần hai mươi phút hơn, và lí do cũng giống như vậy với miếng bít tết, tảng thịt quay hay con gà tây. Nhiệt đi vào thức ăn bằng sự dẫn nhiệt, từng bước nhỏ một. Thời gian cần thiết tăng theo bình phương của khoảng cách.

Trước hết ta mô tả dòng nhiệt qua chảo và vào thức ăn bằng độ dẫn nhiệt. Ta cũng tìm xem thức ăn cần bao nhiêu năng lượng để nóng lên. Sau đó ta viết cân bằng năng lượng của một tấm mỏng và thu được phương trình truyền nhiệt. Từ phương trình này có thời gian khuếch tán $L^2/D$ và định luật bình phương, mà ta kiểm tra bằng thời gian quay gà tây. Tiếp theo ta coi quả trứng là hình cầu và tìm thời gian để tâm của nó đông lại, ở mực nước biển và trên núi. Sau đó nhiệt phải vượt qua bề mặt từ không khí, nước hay dầu, và số Biot cho biết bề mặt hay bên trong quyết định thời gian. Lò vi sóng làm nóng chính nước trong thức ăn, ở những chỗ nóng do một sóng dừng tạo ra. Một bài thực hành với trứng và một thanh sô cô la đo hệ số khuếch tán và tốc độ ánh sáng.

## Mục tiêu

Sau chương này bạn có thể:

- mô tả sự dẫn nhiệt bằng độ dẫn nhiệt, tìm mật độ dòng nhiệt qua đáy chảo, và tìm năng lượng để làm nóng thức ăn từ nhiệt dung của nó;
- rút ra phương trình truyền nhiệt từ cân bằng năng lượng của một tấm, và gộp $k$, $\rho$ và $c_p$ thành hệ số khuếch tán nhiệt;
- giải thích, từ đơn vị và từ phép đổi tỉ lệ, vì sao thời gian nấu tăng theo bình phương của kích thước;
- tính thời gian để tâm quả trứng chín từ số hạng đầu của chuỗi cho hình cầu, và nêu các điều kiện của cách tính này;
- dùng nhiệt độ sôi của nước ở một độ cao để tìm xem luộc trứng trên núi lâu hơn bao nhiêu;
- tìm thông lượng nhiệt từ chất lưu bằng hệ số truyền nhiệt, và dùng số Biot để biết bề mặt hay bên trong quyết định thời gian;
- giải thích các chỗ nóng của lò vi sóng bằng sóng dừng, và tìm công suất mà trường đưa vào thức ăn;
- tìm hệ số khuếch tán từ lõi còn lỏng của trứng và tốc độ ánh sáng từ các chỗ chảy trên một thanh sô cô la, cùng với độ bất định của chúng.

## Bạn đã sẵn sàng chưa?

Chương này dùng định luật Fourier của F3, hàm mũ và hàm lôgarit, và công suất là năng lượng trên một đơn vị thời gian. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại chỗ ghi sau câu hỏi.

::: check chk:cok-ready
1. Một bức tường dày $\qty{0.20}{m}$ có hiệu nhiệt độ $\qty{10}{K}$ giữa hai mặt và dẫn nhiệt với $k = \qty{0.80}{W/(m K)}$. Mật độ dòng nhiệt qua nó bằng bao nhiêu? (F3, @eq:grd-fourier)
2. Một tách trà nguội dần theo $T = T_\mathrm{a} + (T_0 - T_\mathrm{a})\,e^{-t/\tau}$. Sau bao nhiêu hằng số thời gian thì hiệu $T - T_\mathrm{a}$ còn một phần mười giá trị ban đầu? (F3, @eq:fod-cooling-solution)
3. Hãy tìm $\ln 8$ và $e^{-2}$.
4. Một ấm đun nước $\qty{2.0}{kW}$ chạy trong $\qty{90}{s}$. Nó cung cấp bao nhiêu năng lượng? (@eq:bdy-mean-power)
5. Một quả cầu có khối lượng $\qty{60}{g}$ và khối lượng riêng $\qty{1000}{kg/m^3}$. Bán kính của nó bằng bao nhiêu?
:::

## Dự đoán

@fig:cok-predict vẽ hai quả trứng cùng hình dạng trong cùng một nồi nước sôi. Quả thứ hai rộng gấp đôi quả thứ nhất.

::: figure fig:cok-predict {fig=b1-06-predict width=0.7}
Hai quả trứng cùng hình dạng trong một nồi nước sôi. Quả bên phải rộng gấp đôi quả bên trái, nên có khối lượng gấp tám lần. Quả nhỏ chín đều sau 5 phút. Hình vẽ không theo tỉ lệ.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. Quả trứng lớn cần 10 phút, 20 phút hay 40 phút để chín đều như vậy? Nếu cho quả trứng lớn bắt đầu ở nhiệt độ phòng thay vì lấy thẳng từ tủ lạnh thì có nhanh hơn không? @sec:cok-diffusion trả lời câu thứ nhất, còn @sec:cok-egg trả lời câu thứ hai.

# 🧪 Web Testing Guide - EcoLCA Pro

## 🎯 How to Verify Calculations

### Step 1: Access the Application
Open your browser and go to: **http://localhost:3000**

---

## 🔬 ALUMINUM TEST VALUES

### Test Case 1: High-Efficiency Aluminum Recycling

**Enter these values in the frontend form:**

```
Production Scale:              1000
Energy Efficiency:             85
Scrap Ratio:                   90
Recycling Rate:                75
Waste Ratio:                   8
Energy Recovery Rate:          65
Secondary Material Fraction:   75
Material Efficiency:           92
Total Inputs:                  1000
Total Outputs:                 920
Water Usage:                   120
Emission Factor:               1.8
Energy Source:                 Renewable
Process Complexity:            3
Technology Level:              4
Regulatory Compliance:         95
Supply Chain Transparency:     85
```

**Expected Results (from API):**
```
✅ Environmental Efficiency:   43.89%
✅ Circularity Index:          85.00%
✅ Carbon Footprint:           422.00 tons CO₂
✅ Energy Consumption:         2,546,639.31 GJ
✅ Water Usage:                2,652.75 m³
✅ Overall Score:              64.45%
✅ Process Type:               Secondary Processing (expected)
```

**Validation Checklist:**
- [ ] Environmental score matches 43.89% (±2%)
- [ ] Circularity index matches 85% (±2%)
- [ ] Carbon footprint around 422 tons CO₂
- [ ] Overall score matches 64.45% (±2%)
- [ ] No errors in browser console (F12)

---

## 🔶 COPPER TEST VALUES

### Test Case 2: High-Efficiency Copper Recycling

**Enter these values in the frontend form:**

```
Production Scale:              800
Energy Efficiency:             88
Scrap Ratio:                   85
Recycling Rate:                80
Waste Ratio:                   10
Energy Recovery Rate:          60
Secondary Material Fraction:   80
Material Efficiency:           90
Total Inputs:                  800
Total Outputs:                 720
Water Usage:                   150
Emission Factor:               2.2
Energy Source:                 Renewable
Location:                      Urban
Process Complexity:            3
Technology Level:              5
Regulatory Compliance:         96
Supply Chain Transparency:     90
```

**Expected Results (from API):**
```
✅ Environmental Efficiency:   70.00%
✅ Circularity Index:          61.83%
✅ Process Type:               Secondary Copper Recycling
✅ Process Confidence:         70%
✅ Carbon Footprint:           1,857.00 tons CO₂
✅ Energy Consumption:         9,900,000.00 GJ
✅ Water Usage:                25,000.00 m³
✅ Location Factor:            1.00
✅ Energy Source Impact:       1.00
✅ Overall Score:              65.91%
```

**Validation Checklist:**
- [ ] Environmental score matches 70% (±2%)
- [ ] Circularity index matches 61.83% (±2%)
- [ ] Process classified as "Secondary Copper Recycling"
- [ ] Carbon footprint around 1,857 tons CO₂
- [ ] Overall score matches 65.91% (±2%)
- [ ] Location and energy factors display correctly
- [ ] No errors in browser console (F12)

---

## 🔍 How to Verify

### 1. Open Browser Developer Tools
Press **F12** to open DevTools

### 2. Check Network Tab
- Click on "Network" tab
- Submit the form
- Look for the POST request to `/api/submit-solution`
- Click on it and view the "Response" tab
- Compare with expected values above

### 3. Check Console Tab
- Look for any errors (red messages)
- Should see no errors if everything is working

### 4. Visual Verification
Compare the displayed results on screen with expected values:
- Environmental Efficiency Score
- Circularity Index
- Carbon Footprint
- Energy Consumption
- Water Usage
- Overall Sustainability Score

---

## ✅ Success Criteria

**The calculations are CORRECT if:**

1. ✅ Web frontend displays values within ±2% of API expected values
2. ✅ No console errors appear
3. ✅ Network request shows 200 OK status
4. ✅ Response JSON matches expected structure
5. ✅ All metrics display properly formatted
6. ✅ Process classification shows correct type

---

## 📊 Quick Reference Table

| Material | Env Score | Circ Index | Carbon (tons) | Energy (GJ) | Overall Score |
|----------|-----------|------------|---------------|-------------|---------------|
| Aluminum | 43.89%    | 85.00%     | 422.00        | 2,546,639   | 64.45%        |
| Copper   | 70.00%    | 61.83%     | 1,857.00      | 9,900,000   | 65.91%        |

---

## 🐛 Troubleshooting

### If values don't match:

1. **Check Backend is Running**
   ```powershell
   # Should see both backends running
   curl http://localhost:5000/api/health
   curl http://localhost:5001/api/health
   ```

2. **Check All Fields Are Filled**
   - Missing fields will cause incorrect calculations
   - Ensure all required fields have values

3. **Check Browser Console**
   - Press F12 → Console tab
   - Look for JavaScript errors

4. **Check Network Request**
   - Press F12 → Network tab
   - Check the actual data being sent
   - Verify field names match (camelCase)

5. **Verify API Response**
   - In Network tab, click on the request
   - Check "Response" tab
   - Ensure `using_ml_models: true`

---

## 📝 Testing Instructions

### For Aluminum:
1. Open http://localhost:3000
2. Select **"Aluminum"** material
3. Copy values from "Aluminum Test Values" section above
4. Paste into corresponding form fields
5. Click "Calculate LCA" or "Submit"
6. Compare results with expected values
7. ✅ Mark checkboxes if values match

### For Copper:
1. Open http://localhost:3000
2. Select **"Copper"** material
3. Copy values from "Copper Test Values" section above
4. Paste into corresponding form fields
5. Click "Calculate LCA" or "Submit"
6. Compare results with expected values
7. ✅ Mark checkboxes if values match

---

## 🎉 Final Verification

If all checkboxes are marked ✅, then:
- **ML models are working correctly**
- **LCA calculations are accurate**
- **Frontend-Backend integration is successful**
- **System is production-ready!**

---

**Last Updated**: November 27, 2025  
**Test Data Generated From**: Live API responses  
**Backend Version**: Aluminum (20250919_005442), Copper (20250919_025639)
